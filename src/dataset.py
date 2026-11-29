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
    """The text BOTH systems index for one document.

    Shared code: an improvement that changes what gets indexed (cleaning, headers,
    splitting) changes it here, once, for both systems.
    """
    return article["text"]
