"""Hit, reciprocal rank and the sign test, checked on examples worked out by hand.

    .venv/bin/python -m tests.test_metrics
"""
import math

from src.metrics import hit, reciprocal_rank, sign_test


def test_hit_and_reciprocal_rank():
    ranked = ["a", "b", "c", "d"]
    assert hit(ranked, {"c"}) == 1 and reciprocal_rank(ranked, {"c"}) == 1 / 3
    assert hit(ranked, {"d"}) == 0 and reciprocal_rank(ranked, {"d"}) == 0  # rank 4 is outside the top 3
    assert reciprocal_rank(ranked, {"b", "c"}) == 1 / 2  # only the first correct one counts


def test_sign_test():
    # 12 fixed, 2 broken: 14 coin tosses. P(2 or fewer heads) = (1 + 14 + 91) / 2**14,
    # doubled for "either direction".
    assert math.isclose(sign_test(12, 2), 2 * (1 + 14 + 91) / 2 ** 14)
    assert math.isclose(sign_test(4, 2), 2 * (1 + 6 + 15) / 2 ** 6)  # = 0.6875
    assert sign_test(3, 3) == 1.0  # an even split is exactly what luck looks like
    assert sign_test(0, 0) == 1.0  # nothing changed


if __name__ == "__main__":
    test_hit_and_reciprocal_rank()
    test_sign_test()
    print("ok: hit, reciprocal rank and the sign test give the hand-worked answers")
