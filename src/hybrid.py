"""Hybrid search: merge the TF-IDF and MiniLM rankings with reciprocal rank fusion (RRF).

The idea: the two systems fail in opposite ways. TF-IDF misses different wordings of
the same thing; MiniLM can miss exact rare terms such as IDs. Merging their rankings
should keep the strengths of both. Each section gets

    RRF score = 1 / (60 + its rank in TF-IDF) + 1 / (60 + its rank in MiniLM)

Rank 1 is worth 1/61 = 0.0164 and rank 10 is worth 1/70 = 0.0143, so a section that
both systems rank fairly high beats one that a single system ranks first.

Only ranks are used, not scores, because a TF-IDF cosine and a MiniLM cosine are on
different scales: on our 40 questions, TF-IDF's best score has a median of 0.34 and
MiniLM's a median of 0.59. 60 is the value from the paper that introduced RRF (Cormack,
Clarke and Buettcher, 2009).
"""
from src.similarity import top_k

C = 60


class HybridSearch:
    def __init__(self, systems, name="Hybrid (RRF)"):
        self.systems = systems  # already fitted, each on the same sections
        self.name = name  # shown in the results tables

    def fit(self, texts):
        return self  # nothing of its own to build: it only merges the two rankings

    def scores(self, query):
        """Every section's RRF score, in collection order."""
        fused = {}
        for system in self.systems:
            scores = system.scores(query)
            ranking = top_k(scores, len(scores))  # every section, best first
            for rank, (i, _) in enumerate(ranking, start=1):
                fused[i] = fused.get(i, 0.0) + 1 / (C + rank)
        return [fused[i] for i in range(len(fused))]

    def search(self, query, k=3):
        return top_k(self.scores(query), k)
