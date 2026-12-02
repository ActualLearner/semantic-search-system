"""Our re-ranking must give the same order as the library's own ranking of the shortlist.

    .venv/bin/python -m tests.test_rerank
"""
from src.rerank import RerankedSearch

SECTIONS = [
    "Exporters may retain 50% of export earnings in foreign currency.",
    "A person may withdraw up to Birr 200,000 per day in cash.",
    "Banks shall report their foreign exchange position to the National Bank daily.",
    "The exposure to one counterparty shall not exceed 25% of the bank's total capital.",
]
QUESTION = "how much cash can I take out of the bank each day"


class Fixed:
    """A stand-in first stage that always shortlists the same sections, in this order."""
    def search(self, query, k):
        return [(3, 0.9), (0, 0.8), (1, 0.7), (2, 0.6)][:k]


def test_matches_library():
    reranked = RerankedSearch(Fixed(), "test", depth=4).fit(SECTIONS)
    ours = [i for i, _ in reranked.search(QUESTION, k=4)]
    shortlist = [3, 0, 1, 2]
    library = reranked.model.rank(QUESTION, [SECTIONS[i] for i in shortlist])  # the library's own sort
    assert ours == [shortlist[r["corpus_id"]] for r in library]
    assert ours[0] == 1  # the withdrawal rule comes first, although the shortlist had it third


if __name__ == "__main__":
    test_matches_library()
    print("ok: our re-ranking orders the shortlist exactly as the library's own ranking does")
