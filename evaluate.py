"""Run the systems on every labelled question and write the comparison tables.

    python evaluate.py                     -> results/table1.md, results/per_query_table1.md/.jsonl
    python evaluate.py --table2            -> results/table2.md, results/per_query_table2.md/.jsonl
    python evaluate.py --table2 --depth 10 -> the same with a reranker shortlist of 10
    python evaluate.py --shortlist         -> results/shortlist.md

Table 1 is TF-IDF vs MiniLM, as the task asks. Table 2 is the improvement: every row
changes one thing (see src/systems.py), and is compared with MiniLM question by question.
The shortlist check counts how often MiniLM's top N holds a correct section: the most
the reranker, which only re-orders MiniLM's top N, could ever find.

Hit Rate@3 and MRR@3 are computed per question, then averaged overall and per
question type (exact keyword / paraphrase / technical-ambiguous).
"""
import argparse
import json
import time

from src import systems as tables
from src.dataset import ROOT, load_articles, load_queries
from src.metrics import hit, reciprocal_rank, sign_test, summarize
from src.rerank import DEPTH

K = 3
TYPES = ["exact", "paraphrase", "technical"]
RESULTS = ROOT / "results"
SHORTLISTS = [3, 10, 20, 30, 50]


def run(systems, articles, queries):
    """Per question and system: the top-3 document ids with scores, hit and reciprocal rank.
    Also returns each system's mean search time per question, in milliseconds."""
    ids = [a["id"] for a in articles]
    rows, seconds = [], {s.name: 0.0 for s in systems}
    for q in queries:
        relevant = set(q["relevant"])
        for system in systems:
            start = time.perf_counter()
            results = system.search(q["query"], K)
            seconds[system.name] += time.perf_counter() - start
            top = [(ids[i], round(score, 4)) for i, score in results]
            ranked = [doc for doc, _ in top]
            rows.append({"id": q["id"], "query": q["query"], "type": q["type"],
                         "relevant": sorted(relevant), "system": system.name, "top": top,
                         "hit": hit(ranked, relevant, K), "rr": reciprocal_rank(ranked, relevant, K)})
    return rows, {name: 1000 * t / len(queries) for name, t in seconds.items()}


def table(rows, systems):
    lines = ["| System | Questions | Hit Rate@3 | MRR@3 |", "|---|---|---|---|"]
    for s in systems:
        m = summarize([r for r in rows if r["system"] == s.name])
        lines.append(f"| {s.name} | {m['n']} | {m['hit_rate']:.2f} | {m['mrr']:.2f} |")
    lines += ["", "By question type (Hit Rate@3 / MRR@3):", "",
              "| Type | Questions | " + " | ".join(s.name for s in systems) + " |",
              "|---|---|" + "---|" * len(systems)]
    for t in TYPES:
        cells = []
        for s in systems:
            m = summarize([r for r in rows if r["system"] == s.name and r["type"] == t])
            cells.append(f"{m['hit_rate']:.2f} / {m['mrr']:.2f}")
        n = len({r["id"] for r in rows if r["type"] == t})
        lines.append(f"| {t} | {n} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def changes(rows, systems, latency, baseline="MiniLM"):
    """Question by question against the baseline: which misses became hits (fixed), which
    hits became misses (broken), and whether that split could be luck (sign test)."""
    base = {r["id"]: r for r in rows if r["system"] == baseline}
    lines = [f"Compared with {baseline}, question by question "
             "(a question is fixed if it was a miss and is now a hit):", "",
             "| System | Fixed | Broken | Sign test p | Ranked higher / lower | Search time per question "
             "| Fixed questions | Broken questions |",
             "|---|---|---|---|---|---|---|---|"]
    for s in systems:
        if s.name == baseline:
            continue
        mine = [r for r in rows if r["system"] == s.name]
        fixed = [r["id"] for r in mine if r["hit"] and not base[r["id"]]["hit"]]
        broken = [r["id"] for r in mine if base[r["id"]]["hit"] and not r["hit"]]
        higher = sum(r["rr"] > base[r["id"]]["rr"] for r in mine)  # first correct section moved up
        lower = sum(r["rr"] < base[r["id"]]["rr"] for r in mine)
        p = sign_test(len(fixed), len(broken))
        lines.append(f"| {s.name} | {len(fixed)} | {len(broken)} | {p:.2f} | {higher} / {lower} "
                     f"| {latency[s.name]:.0f} ms | {', '.join(fixed) or '-'} | {', '.join(broken) or '-'} |")
    return "\n".join(lines)


def shortlist(minilm, articles, queries):
    """For each N in SHORTLISTS: how many questions have a correct section in MiniLM's top N."""
    ids = [a["id"] for a in articles]
    found = {n: 0 for n in SHORTLISTS}
    for q in queries:
        ranked = [ids[i] for i, _ in minilm.search(q["query"], max(SHORTLISTS))]
        for n in SHORTLISTS:
            found[n] += hit(ranked, set(q["relevant"]), n)
    lines = ["# shortlist", "", "How many questions have a correct section in MiniLM's top N",
             "(the reranker only re-orders this shortlist, so it can't do better):", "",
             "| N | Questions | Share |", "|---|---|---|"]
    lines += [f"| {n} | {found[n]} of {len(queries)} | {found[n] / len(queries):.2f} |" for n in SHORTLISTS]
    return "\n".join(lines) + "\n"


def bold(text):
    return f"**{text}**"


def per_query(rows, systems):
    """Readable list: every question, its correct sections, and what each system returned."""
    out = []
    for qid in dict.fromkeys(r["id"] for r in rows):
        group = [r for r in rows if r["id"] == qid]
        first = group[0]
        out.append(f"### {qid} ({first['type']}): {first['query']}\nCorrect: {', '.join(first['relevant'])}\n")
        for r in group:
            # correct sections in bold: **FXD/01/2024:6.5** (0.644)
            got = ", ".join(f"{bold(d) if d in first['relevant'] else d} ({s:.3f})" for d, s in r["top"])
            out.append(f"- {r['system']}: {'HIT' if r['hit'] else 'MISS'} (RR {r['rr']:.2f}) - {got}")
        out.append("")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--table2", action="store_true", help="run the improvement (table 2) instead of table 1")
    parser.add_argument("--depth", type=int, default=DEPTH,
                        help=f"table 2: how many MiniLM results the reranker re-reads (default {DEPTH})")
    parser.add_argument("--shortlist", action="store_true",
                        help="count how often MiniLM's top N holds a correct section")
    args = parser.parse_args()

    articles = load_articles()
    # Hit Rate and MRR need a correct answer; the unanswerable questions are in data/out_of_scope.jsonl
    queries = [q for q in load_queries() if q["relevant"]]
    RESULTS.mkdir(exist_ok=True)
    if args.shortlist:
        minilm, sections = tables.table1(articles)[1]
        report = shortlist(minilm.fit(sections), articles, queries)
        (RESULTS / "shortlist.md").write_text(report)
        print(report)
        return
    if args.table2:
        name = "table2" if args.depth == DEPTH else f"table2_depth{args.depth}"
        pairs = tables.table2(articles, args.depth)
    else:
        name = "table1"
        pairs = tables.table1(articles)

    systems, timings = [], {}
    for system, texts in pairs:
        start = time.perf_counter()
        system.fit(texts)
        timings[system.name] = time.perf_counter() - start
        systems.append(system)

    rows, latency = run(systems, articles, queries)
    summary = (f"# {name}\n\n{len(articles)} documents, {len(queries)} labelled questions, k = {K}.\n"
               f"Index build time: " + ", ".join(f"{n} {t:.1f} s" for n, t in timings.items()) + "\n"
               f"Search time per question: " + ", ".join(f"{n} {t:.1f} ms" for n, t in latency.items()) + "\n\n"
               + table(rows, systems) + "\n")
    if args.table2:
        summary += "\n" + changes(rows, systems, latency) + "\n"
        # The control: the same reranker on the same shortlist, so the only difference is the header.
        reranked = [s for s in systems if s.name == tables.RERANKED]
        summary += "\n" + changes(rows, reranked, latency, baseline=tables.RERANKED_CONTROL) + "\n"
    (RESULTS / f"{name}.md").write_text(summary)
    (RESULTS / f"per_query_{name}.md").write_text(per_query(rows, systems))
    with open(RESULTS / f"per_query_{name}.jsonl", "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    print(summary)


if __name__ == "__main__":
    main()
