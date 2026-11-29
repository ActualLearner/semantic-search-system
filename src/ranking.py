"""Shared by both systems: turn one score per document into a ranked top-k."""
import numpy as np


def top_k(scores, k=3):
    """Indices and scores of the k best documents, best first.

    Ties keep document order (stable sort), so results are reproducible.
    """
    order = np.argsort(-scores, kind="stable")[:k]
    return [(int(i), float(scores[i])) for i in order]
