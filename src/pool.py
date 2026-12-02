"""Pooling: list the sections the systems found that nobody has judged yet.

    python -m src.pool            -> data/notes/pool_candidates.md (pass 1, the judging worksheet)
    python -m src.pool --table2   -> data/notes/pool_candidates_table2.md (pass 2)

The labels were written by reading the directives, before either system was run. This
script then runs both systems (TF-IDF and MiniLM, on the same text as evaluate.py) for
every question, in-scope and out-of-scope, and collects the top POOL_DEPTH sections of
each. Sections already labelled relevant are dropped; the rest are written out with
their full text so each can be judged by reading it. The judgements themselves are
recorded by hand in data/notes/pooling_log.md.

By default it reads the labels as they were before pooling
(data/notes/labels_before_pooling.jsonl), so the pool can be rebuilt exactly.

Pass 2 (--table2) does the same for the new systems in table 2, at depth 3 (the depth
Hit Rate@3 and MRR@3 look at). Without it, a correct section that only a new system
finds would count as wrong, just because nobody ever looked at it. Pass 2 skips every
pair pass 1 already judged: the blind labels plus TF-IDF's and MiniLM's top 5.
"""
import argparse
from collections import Counter

from src import systems as tables
from src.dataset import ROOT, load_articles, load_jsonl

POOL_DEPTH = 5
POOL2_DEPTH = 3
BLIND_LABELS = ROOT / "data" / "notes" / "labels_before_pooling.jsonl"
OUT_OF_SCOPE = ROOT / "data" / "out_of_scope.jsonl"
WORKSHEET = ROOT / "data" / "notes" / "pool_candidates.md"
WORKSHEET2 = ROOT / "data" / "notes" / "pool_candidates_table2.md"


def pool(systems, articles, queries, depth, judged):
    """Per question: the sections in any system's top `depth` that are not in judged[question id],
    with who found them."""
    out = []
    for q in queries:
        found = {}  # doc id -> ["TF-IDF #2", "MiniLM #5"]
        for s in systems:
            for rank, (i, _) in enumerate(s.search(q["query"], depth), start=1):
                doc = articles[i]["id"]
                if doc not in judged[q["id"]]:
                    found.setdefault(doc, []).append(f"{s.name} #{rank}")
        out.append((q, found))
    return out


def fitted(pairs):
    for system, texts in pairs:
        system.fit(texts)
    return [system for system, _ in pairs]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--labels", default=str(BLIND_LABELS), help="question file with the labels to pool against")
    parser.add_argument("--table2", action="store_true",
                        help="pass 2: the table-2 systems' top 3, minus everything pass 1 judged")
    args = parser.parse_args()

    articles = load_articles()
    by_id = {a["id"]: a for a in articles}
    queries = load_jsonl(args.labels) + load_jsonl(OUT_OF_SCOPE)
    judged = {q["id"]: set(q.get("relevant", [])) for q in queries}
    baseline = fitted(tables.table1(articles))  # TF-IDF and MiniLM
    results = pool(baseline, articles, queries, POOL_DEPTH, judged)
    depth, worksheet, title = POOL_DEPTH, WORKSHEET, f"top {POOL_DEPTH} of each system, minus labelled sections"

    if args.table2:
        for q, found in results:  # what pass 1 judged, on top of the labels
            judged[q["id"]] |= set(found)
        new = fitted(tables.table2(articles))[2:]  # rows 1-2 of table 2 are TF-IDF and MiniLM again
        results = pool(new, articles, queries, POOL2_DEPTH, judged)
        depth, worksheet = POOL2_DEPTH, WORKSHEET2
        title = f"pass 2: top {POOL2_DEPTH} of each table-2 system, minus everything pass 1 judged"

    n = sum(len(found) for _, found in results)
    per_system = Counter(hit.split(" #")[0] for _, found in results for hits in found.values() for hit in hits)
    lines = [f"# Pool candidates ({title})", "",
             f"{len(queries)} questions, {n} candidate (question, section) pairs to judge. "
             f"Hits per system: " + ", ".join(f"{k} {v}" for k, v in per_system.items()) + ".", ""]
    for q, found in results:
        lines += [f"## {q['id']} ({q.get('type', 'out-of-scope')}): {q['query']}",
                  f"Labelled: {', '.join(q.get('relevant', [])) or 'none'}", ""]
        for doc, hits in found.items():
            a = by_id[doc]
            lines += [f"- **{doc}** [{', '.join(hits)}] {a['heading']}",
                      f"  > {' '.join(a['text'].split())}", ""]
    worksheet.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{n} candidates for {len(queries)} questions (depth {depth}) -> {worksheet.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
