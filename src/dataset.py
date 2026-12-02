"""Loading the documents and questions, and deciding what text the systems search.

data/articles.jsonl  one document (a numbered section) per line: id, directive, directive_title,
                     article, section, heading, annex, boilerplate, text
data/queries.jsonl   one question per line: id, query, type, relevant (correct document ids)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "data" / "articles.jsonl"
QUERIES = ROOT / "data" / "queries.jsonl"


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_articles():
    return load_jsonl(ARTICLES)


def load_queries():
    return load_jsonl(QUERIES)


def document_text(article):
    """A section's own words only. TF-IDF and MiniLM index this in table 1, and in table 2
    MiniLM still builds the reranker's shortlist from it."""
    return article["text"]


def text_with_header(article):
    """The same section, with its directive title and article heading written in front:

        SBB/87/2024 LARGE EXPOSURES > Exposure Limits
        4.1 The aggregate sum of all exposures ... shall at no time exceed twenty five
        percent (25%) of the total capital of the bank.

    On its own, this section never says "large exposure": those words are only in the
    title above it. The header puts them back. Used in table 2, the improvement.
    """
    return f"{article['directive_title']} > {article['heading']}\n{article['text']}"
