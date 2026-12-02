"""Hit Rate@k and MRR@k, as defined in the task, and a check of whether a difference is luck.

hit and reciprocal_rank take the ranked article ids a system returned and the set of
correct ids for the question (its labels in data/queries.jsonl).
"""
import math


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


def sign_test(fixed, broken):
    """Could a change that fixed `fixed` questions and broke `broken` ones be just luck?

    Only the questions that changed count. If the change made no real difference, each
    of them would be equally likely to go either way, like a coin toss. This returns the
    chance of a split at least this uneven, in either direction, from fair coin tosses.
    Below 0.05 is the usual bar for "probably not luck".

        sign_test(12, 2) = 0.013    12 vs 2 from 14 coin tosses is rare: probably real
        sign_test(4, 2)  = 0.69     4 vs 2 happens often by luck

    The chance of exactly i heads in n tosses is comb(n, i) / 2**n.
    (This is the exact sign test, also called McNemar's exact test.)
    """
    n = fixed + broken
    if n == 0:
        return 1.0
    fewer = min(fixed, broken)
    one_side = sum(math.comb(n, i) for i in range(fewer + 1)) / 2 ** n
    return min(1.0, 2 * one_side)
