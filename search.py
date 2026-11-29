"""Live demo: ask a question, see each system's top results with scores.

    python search.py "can I keep dollars from my exports?"
    python search.py "mobile money wallet limit" --system keyword -k 5
"""
import argparse
import textwrap

from src.dataset import document_text, load_articles
from src.keyword_search import KeywordSearch
from src.semantic_search import SemanticSearch


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query")
    parser.add_argument("--system", choices=["keyword", "semantic", "both"], default="both")
    parser.add_argument("-k", type=int, default=3)
    args = parser.parse_args()

    articles = load_articles()
    texts = [document_text(a) for a in articles]
    systems = []
    if args.system in ("keyword", "both"):
        systems.append(KeywordSearch())
    if args.system in ("semantic", "both"):
        systems.append(SemanticSearch())

    for system in systems:
        system.fit(texts)
        print(f"\n== {system.name}")
        for rank, (i, score) in enumerate(system.search(args.query, args.k), start=1):
            a = articles[i]
            print(f"{rank}. [{score:.3f}] {a['directive']} {a['article']}: {a['heading']}")
            body = " ".join(a["text"].split())
            print(textwrap.indent(textwrap.shorten(body, 220), "     "))


if __name__ == "__main__":
    main()
