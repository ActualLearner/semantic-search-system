"""Hit Rate@k and MRR@k, as defined in the task.

Both take the ranked article ids a system returned and the set of correct ids
(labelled before any system was run).
"""


def hit(ranked, relevant, k=3):
    """1 if at least one correct article is in the top k, else 0."""
    return int(any(doc in relevant for doc in ranked[:k]))


def reciprocal_rank(ranked, relevant, k=3):
    """1/rank of the first correct article in the top k (1, 1/2, 1/3), else 0."""
    for rank, doc in enumerate(ranked[:k], start=1):
        if doc in relevant:
            return 1 / rank
    return 0.0


def summarize(rows):
    """Hit Rate@k and MRR@k over per-question rows with 'hit' and 'rr' fields."""
    n = len(rows)
    return {
        "n": n,
        "hit_rate": sum(r["hit"] for r in rows) / n if n else 0.0,
        "mrr": sum(r["rr"] for r in rows) / n if n else 0.0,
    }
