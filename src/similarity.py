"""Comparing vectors and ranking documents. Both search systems use this file.

A vector is a list of numbers that stands for a text. Two texts are similar when their
vectors point in the same direction. Cosine similarity measures that:
1 = same direction, 0 = nothing in common, -1 = opposite.
"""
import math


def dot(a, b):
    """Dot product: multiply the two vectors number by number, then add it all up.

        dot([1, 2, 3], [4, 5, 6]) = 1*4 + 2*5 + 3*6 = 32

    MiniLM vectors are plain lists of 384 numbers. TF-IDF vectors are stored as
    {word: weight} dicts that leave out the words with weight 0 (see keyword_search.py),
    so for dicts only the words found in both add anything.
    """
    if isinstance(a, dict):
        return sum(weight * b[word] for word, weight in a.items() if word in b)
    return sum(x * y for x, y in zip(a, b))


def length(a):
    """How long the vector is (Pythagoras): the square root of dot(a, a).

        length([3, 4]) = sqrt(3*3 + 4*4) = 5
    """
    return math.sqrt(dot(a, a))


def cosine_similarity(a, b):
    """cosine(a, b) = dot(a, b) / (length(a) * length(b))

    Dividing by the lengths means only the direction counts, not the size, so a long
    section and a short question can still score 1. A vector of all zeros has no
    direction (a question made only of words no section uses), so it scores 0.
    """
    lengths = length(a) * length(b)
    if lengths == 0:
        return 0.0
    return dot(a, b) / lengths


def top_k(scores, k=3):
    """The k best documents as (document number, score) pairs, best first.

    scores[i] is document i's score. Python's sort is stable: documents with equal
    scores stay in collection order, so every run gives the same result.
    """
    best_first = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    return [(i, scores[i]) for i in best_first[:k]]
