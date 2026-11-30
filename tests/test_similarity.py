"""Our vector maths, checked on examples small enough to work out by hand.

    .venv/bin/python -m tests.test_similarity
"""
import math

from src.similarity import cosine_similarity, dot, length, top_k


def test_by_hand():
    assert dot([1, 2, 3], [4, 5, 6]) == 32  # 1*4 + 2*5 + 3*6
    assert length([3, 4]) == 5  # sqrt(9 + 16)
    assert math.isclose(cosine_similarity([1, 2], [2, 4]), 1)  # same direction, different size
    assert cosine_similarity([1, 0], [0, 1]) == 0  # at right angles: nothing in common
    assert math.isclose(cosine_similarity([1, 2], [-1, -2]), -1)  # opposite
    assert cosine_similarity([0, 0], [1, 2]) == 0  # an all-zero vector has no direction


def test_dict_equals_list():
    """A {word: weight} dict must score exactly like the full list it stands for."""
    vocabulary = ["bank", "cash", "export", "limit"]
    a = {"cash": 2.0, "limit": 1.5}
    b = {"bank": 1.0, "cash": 0.5, "limit": 3.0}
    full_a = [a.get(word, 0) for word in vocabulary]
    full_b = [b.get(word, 0) for word in vocabulary]
    assert math.isclose(cosine_similarity(a, b), cosine_similarity(full_a, full_b))


def test_top_k():
    assert top_k([0.2, 0.9, 0.5, 0.9]) == [(1, 0.9), (3, 0.9), (2, 0.5)]  # a tie keeps collection order


if __name__ == "__main__":
    test_by_hand()
    test_dict_equals_list()
    test_top_k()
    print("ok: dot, length, cosine similarity and top-k give the hand-worked answers")
