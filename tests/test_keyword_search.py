"""Our hand-written TF-IDF must give the same scores as scikit-learn's standard one.

    .venv/bin/python -m tests.test_keyword_search
"""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from src.keyword_search import KeywordSearch

DOCS = [
    "Reset your account password via the recovery page.",
    "Pay tuition fees online or at bank branches. Fees are due each semester.",
    "Directive No. FXD/01/2024: exporters may retain 50% of export earnings in foreign currency.",
    "Mobile money wallets have a daily transaction limit set by the National Bank.",
]
QUERIES = ["forgot my password", "how much export earnings can exporters keep",
           "FXD/01/2024", "daily limit for wallets", "words never seen anywhere"]


def test_matches_sklearn():
    ours = KeywordSearch().fit(DOCS)
    ref = TfidfVectorizer().fit(DOCS)
    ref_docs = ref.transform(DOCS).toarray()
    for q in QUERIES:
        expected = ref_docs @ ref.transform([q]).toarray()[0]
        assert np.allclose(ours.scores(q), expected), q


if __name__ == "__main__":
    test_matches_sklearn()
    print("ok: hand-written TF-IDF matches scikit-learn on", len(QUERIES), "queries")
