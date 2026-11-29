"""System A: keyword search with TF-IDF and cosine similarity, written by hand.

It follows scikit-learn's TfidfVectorizer defaults, so the baseline is the standard one:
- lowercase, tokens are runs of 2+ word characters (so "FXD/01/2024" -> "fxd", "01", "2024")
- no stop-word removal
- tf = raw count of the term in the document
- idf = ln((1 + n_docs) / (1 + doc_freq)) + 1   ("smoothed": no division by zero, no zero weights)
- each vector is L2-normalised, so cosine similarity is a plain dot product
"""
import re
from collections import Counter

import numpy as np

from src.ranking import top_k

TOKEN = re.compile(r"(?u)\b\w\w+\b")


def tokenize(text):
    return TOKEN.findall(text.lower())


class KeywordSearch:
    name = "TF-IDF"

    def fit(self, texts):
        docs = [Counter(tokenize(t)) for t in texts]
        self.vocab = {term: i for i, term in enumerate(sorted(set().union(*docs)))}
        doc_freq = np.zeros(len(self.vocab))
        for counts in docs:
            for term in counts:
                doc_freq[self.vocab[term]] += 1
        self.idf = np.log((1 + len(docs)) / (1 + doc_freq)) + 1
        self.matrix = np.vstack([self._vector(counts) for counts in docs])
        return self

    def _vector(self, counts):
        v = np.zeros(len(self.vocab))
        for term, n in counts.items():
            if term in self.vocab:  # query words never seen in the documents carry no weight
                v[self.vocab[term]] = n
        v *= self.idf
        norm = np.linalg.norm(v)
        return v / norm if norm else v

    def scores(self, query):
        """Cosine similarity between the query and every document."""
        return self.matrix @ self._vector(Counter(tokenize(query)))

    def search(self, query, k=3):
        return top_k(self.scores(query), k)
