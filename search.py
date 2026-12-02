"""Live demo: ask a question, see each system's top results with scores.

    python search.py "can I keep dollars from my exports?"
    python search.py "large exposure limit of a bank" --system improved -k 5
    python search.py                 (no question: build the indexes once, then keep asking)

Systems: keyword (TF-IDF), semantic (MiniLM), improved (MiniLM + reranker reading the
headers, from table 2), or all three (the default).
TF-IDF and MiniLM scores are cosines (0 to 1 here); the reranker's are its raw scores
(no fixed range, higher = more relevant, below 0 = it leans "not relevant").
"""
import argparse
import textwrap

from src.dataset import document_text, load_articles, text_with_header
from src.keyword_search import KeywordSearch
from src.rerank import RerankedSearch
from src.semantic_search import SemanticSearch


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query", nargs="?", help="leave out to ask several questions in a row")
    parser.add_argument("--system", choices=["keyword", "semantic", "improved", "all"], default="all")
    parser.add_argument("-k", type=int, default=3)
    args = parser.parse_args()

    articles = load_articles()
    sections = [document_text(a) for a in articles]
    shown = []
    if args.system in ("keyword", "all"):
        shown.append(KeywordSearch().fit(sections))
    if args.system in ("semantic", "improved", "all"):
        minilm = SemanticSearch().fit(sections)  # the improved system needs it for its shortlist
        if args.system != "improved":
            shown.append(minilm)
    if args.system in ("improved", "all"):
        reranker = RerankedSearch(minilm, "MiniLM + reranker (with headers)")
        shown.append(reranker.fit([text_with_header(a) for a in articles]))

    if args.query:
        show(args.query, shown, articles, args.k)
        return
    while True:  # loading takes ~40 s (~20 s of it is building MiniLM's index), so do it once
        try:
            query = input("\nquestion> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if query:
            show(query, shown, articles, args.k)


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
