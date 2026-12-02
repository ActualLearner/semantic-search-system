"""Reciprocal rank fusion, checked on a 3-section example worked out by hand.

    .venv/bin/python -m tests.test_hybrid
"""
import math

from src.hybrid import HybridSearch


class Fixed:
    """A stand-in system that gives the same scores for every question."""
    def __init__(self, scores):
        self.fixed = scores

    def scores(self, query):
        return self.fixed


def test_rrf_by_hand():
    # System 1 ranks the sections 0, 1, 2. System 2 ranks them 2, 0, 1.
    hybrid = HybridSearch([Fixed([0.9, 0.5, 0.1]), Fixed([0.6, 0.2, 0.8])])
    expected = [1 / 61 + 1 / 62,   # section 0: rank 1 and rank 2
                1 / 62 + 1 / 63,   # section 1: rank 2 and rank 3
                1 / 63 + 1 / 61]   # section 2: rank 3 and rank 1
    assert all(math.isclose(a, b) for a, b in zip(hybrid.scores("any"), expected))
    assert [i for i, _ in hybrid.search("any", 3)] == [0, 2, 1]


if __name__ == "__main__":
    test_rrf_by_hand()
    print("ok: reciprocal rank fusion gives the hand-worked scores and order")
