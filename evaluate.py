"""Run both systems on every labelled question and write the comparison table.

    python evaluate.py            -> results/table1.md, results/per_query_table1.md/.jsonl

Hit Rate@3 and MRR@3 are computed per question, then averaged overall and per
question type (exact keyword / paraphrase / technical-ambiguous).
"""
import argparse
import json
import time

from src.dataset import ROOT, document_text, load_articles, load_queries
from src.keyword_search import KeywordSearch
from src.metrics import hit, reciprocal_rank, summarize
from src.semantic_search import SemanticSearch

K = 3
TYPES = ["exact", "paraphrase", "technical"]
RESULTS = ROOT / "results"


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


def per_query(rows, systems):
    """Readable list: every question, its correct sections, and what each system returned."""
    out = []
    for qid in dict.fromkeys(r["id"] for r in rows):
        group = [r for r in rows if r["id"] == qid]
        first = group[0]
        out.append(f"### {qid} ({first['type']}): {first['query']}\nCorrect: {', '.join(first['relevant'])}\n")
        for r in group:
            got = ", ".join(f"{'**' if d in first['relevant'] else ''}{d}{'**' if d in first['relevant'] else ''} ({s:.3f})"
                            for d, s in r["top"])
            out.append(f"- {r['system']}: {'HIT' if r['hit'] else 'MISS'} (RR {r['rr']:.2f}) - {got}")
        out.append("")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", default="table1", help="output name, e.g. table2 after an improvement")
    args = parser.parse_args()

    articles = load_articles()
    # Hit Rate and MRR need a correct answer; the unanswerable questions are in data/out_of_scope.jsonl
    queries = [q for q in load_queries() if q["relevant"]]
    texts = [document_text(a) for a in articles]

    systems, timings = [KeywordSearch(), SemanticSearch()], {}
    for s in systems:
        start = time.perf_counter()
        s.fit(texts)
        timings[s.name] = time.perf_counter() - start

    rows, latency = run(systems, articles, queries)
    RESULTS.mkdir(exist_ok=True)
    summary = (f"# {args.name}\n\n{len(articles)} documents, {len(queries)} labelled questions, k = {K}.\n"
               f"Index build time: " + ", ".join(f"{n} {t:.1f} s" for n, t in timings.items()) + "\n"
               f"Search time per question: " + ", ".join(f"{n} {t:.1f} ms" for n, t in latency.items()) + "\n\n"
               + table(rows, systems) + "\n")
    (RESULTS / f"{args.name}.md").write_text(summary)
    (RESULTS / f"per_query_{args.name}.md").write_text(per_query(rows, systems))
    with open(RESULTS / f"per_query_{args.name}.jsonl", "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    print(summary)


if __name__ == "__main__":
    main()
