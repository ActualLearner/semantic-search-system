"""Our averaging of MiniLM's word-piece vectors must give the same text vector as the library's own.

    .venv/bin/python -m tests.test_semantic_search
"""
import math

from src.semantic_search import SemanticSearch
from src.similarity import cosine_similarity

TEXTS = [
    "Exporters may retain 50% of export earnings in foreign currency.",
    "How much cash can I withdraw from the bank in one day?",
    "Directive No. FXD/01/2024",
]


def test_matches_library():
    search = SemanticSearch()
    ours = search.embed(TEXTS)
    library = search.model.encode(TEXTS)  # the library's own averaging, as numpy arrays
    for text, a, b in zip(TEXTS, ours, library):
        # The library also scales its vectors to length 1, so compare directions.
        assert math.isclose(cosine_similarity(a, b.tolist()), 1, abs_tol=1e-9), text


if __name__ == "__main__":
    test_matches_library()
    print("ok: our averaged vectors point the same way as the library's on", len(TEXTS), "texts")
