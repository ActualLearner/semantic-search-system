"""Pooling pass: list each system's top-5 sections that the labels do not already mark.

    python -m src.pool            -> data/notes/pool_candidates.md (the judging worksheet)

The labels were written by reading the directives, before either system was run. This
script then runs both systems (TF-IDF and MiniLM, on the same text as evaluate.py) for
every question, in-scope and out-of-scope, and collects the top POOL_DEPTH sections of
each. Sections already labelled relevant are dropped; the rest are written out with
their full text so each can be judged by reading it. The judgements themselves are
recorded by hand in data/notes/pooling_log.md.

By default it reads the labels as they were before pooling
(data/notes/labels_before_pooling.jsonl), so the pool can be rebuilt exactly.
"""
import argparse
from collections import Counter

from src.dataset import ROOT, document_text, load_articles, load_jsonl
from src.keyword_search import KeywordSearch
from src.semantic_search import SemanticSearch

POOL_DEPTH = 5
BLIND_LABELS = ROOT / "data" / "notes" / "labels_before_pooling.jsonl"
OUT_OF_SCOPE = ROOT / "data" / "out_of_scope.jsonl"
WORKSHEET = ROOT / "data" / "notes" / "pool_candidates.md"


def pool(systems, articles, queries, depth=POOL_DEPTH):
    """Per question: the unlabelled sections in any system's top `depth`, with who found them."""
    out = []
    for q in queries:
        labelled = set(q.get("relevant", []))
        found = {}  # doc id -> ["TF-IDF #2", "MiniLM #5"]
        for s in systems:
            for rank, (i, _) in enumerate(s.search(q["query"], depth), start=1):
                doc = articles[i]["id"]
                if doc not in labelled:
                    found.setdefault(doc, []).append(f"{s.name} #{rank}")
        out.append((q, found))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--labels", default=str(BLIND_LABELS), help="question file with the labels to pool against")
    args = parser.parse_args()

    articles = load_articles()
    by_id = {a["id"]: a for a in articles}
    queries = load_jsonl(args.labels) + load_jsonl(OUT_OF_SCOPE)
    systems = [KeywordSearch(), SemanticSearch()]
    texts = [document_text(a) for a in articles]
    for s in systems:
        s.fit(texts)

    results = pool(systems, articles, queries)
    n = sum(len(found) for _, found in results)
    per_system = Counter(hit.split(" #")[0] for _, found in results for hits in found.values() for hit in hits)
    lines = [f"# Pool candidates (top {POOL_DEPTH} of each system, minus labelled sections)", "",
             f"{len(queries)} questions, {n} candidate (question, section) pairs to judge. "
             f"Hits per system: " + ", ".join(f"{k} {v}" for k, v in per_system.items()) + ".", ""]
    for q, found in results:
        lines += [f"## {q['id']} ({q.get('type', 'out-of-scope')}): {q['query']}",
                  f"Labelled: {', '.join(q.get('relevant', [])) or 'none'}", ""]
        for doc, hits in found.items():
            a = by_id[doc]
            lines += [f"- **{doc}** [{', '.join(hits)}] {a['heading']}",
                      f"  > {' '.join(a['text'].split())}", ""]
    WORKSHEET.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{n} candidates for {len(queries)} questions -> {WORKSHEET.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
