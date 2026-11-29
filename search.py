"""Live demo: ask a question, see each system's top results with scores.

    python search.py "can I keep dollars from my exports?"
    python search.py "mobile money wallet limit" --system keyword -k 5
    python search.py                 (no question: build the indexes once, then keep asking)
"""
import argparse
import textwrap

from src.dataset import document_text, load_articles
from src.keyword_search import KeywordSearch
from src.semantic_search import SemanticSearch


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query", nargs="?", help="leave out to ask several questions in a row")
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

    if args.query:
        show(args.query, systems, articles, args.k)
        return
    while True:  # the semantic index takes ~20 s to build, so build it once and reuse it
        try:
            query = input("\nquestion> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if query:
            show(query, systems, articles, args.k)


def show(query, systems, articles, k):
    for system in systems:
        print(f"\n== {system.name}")
        for rank, (i, score) in enumerate(system.search(query, k), start=1):
            a = articles[i]
            print(f"{rank}. [{score:.3f}] {a['id']}  {a['heading']}")
            body = " ".join(a["text"].split())
            print(textwrap.indent(textwrap.shorten(body, 220), "     "))


if __name__ == "__main__":
    main()
