"""Export the collection in BEIR format, so any BEIR-compatible tool can score it.

    python -m src.export_beir     -> data/beir/corpus.jsonl, queries.jsonl, qrels/test.tsv

BEIR format (https://github.com/beir-cellar/beir/wiki/Load-your-custom-dataset):
- corpus.jsonl   one document per line: _id, title, text
- queries.jsonl  one question per line: _id, text
- qrels/test.tsv query-id, corpus-id, score; first row is the header

`title` is the directive and the article heading ("FXD/01/2024 FOREIGN EXCHANGE: CASH
LIMITS"); `text` is the section's own text, exactly as in data/articles.jsonl. BEIR
models usually index title + text together, so they see the headers, like the "with
headers" systems of table 2 (dataset.text_with_header). Table 1 indexes `text` only.

Only the labelled questions are exported (every one has at least one relevant section).
The out-of-scope questions stay in data/out_of_scope.jsonl: they have no qrels, so BEIR
tools would skip them anyway.
"""
import json

from src.dataset import ROOT, load_articles, load_queries

BEIR = ROOT / "data" / "beir"


def main():
    articles = load_articles()
    queries = load_queries()
    ids = {a["id"] for a in articles}
    (BEIR / "qrels").mkdir(parents=True, exist_ok=True)

    with open(BEIR / "corpus.jsonl", "w", encoding="utf-8") as f:
        for a in articles:
            title = f"{a['directive_title']}: {a['heading']}"
            f.write(json.dumps({"_id": a["id"], "title": title, "text": a["text"]}, ensure_ascii=False) + "\n")

    with open(BEIR / "queries.jsonl", "w", encoding="utf-8") as f:
        for q in queries:
            f.write(json.dumps({"_id": q["id"], "text": q["query"]}, ensure_ascii=False) + "\n")

    pairs = [(q["id"], doc) for q in queries for doc in q["relevant"]]
    assert all(doc in ids for _, doc in pairs), "a label points to a section that is not in the corpus"
    with open(BEIR / "qrels" / "test.tsv", "w", encoding="utf-8") as f:
        f.write("query-id\tcorpus-id\tscore\n")
        f.writelines(f"{qid}\t{doc}\t1\n" for qid, doc in pairs)

    print(f"{len(articles)} documents, {len(queries)} queries, {len(pairs)} qrels -> {BEIR.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
