"""Re-ranking (the improvement in table 2): MiniLM makes a shortlist, then a cross-encoder
re-reads it and re-orders it.

Two stages (the "retrieve, then re-rank" pattern from the sentence-transformers docs):

1. MiniLM (system B) scores all 643 sections and keeps its best DEPTH = 20. This is fast
   because every section's vector was made in advance. But each section's vector was
   made without seeing the question, so details get lost.
2. A cross-encoder reads the question and one shortlisted section together, as one
   text, and gives one relevance score. It can check details, because it sees both at
   once. It is slower: one transformer run per (question, section) pair, 20 per question.
   That's why it only reads the shortlist, never all 643 sections.

Why 20: the reranker can only re-order what is in the shortlist. MiniLM's top 20 holds a
correct section for 39 of the 40 questions, its top 10 for 37 (`python evaluate.py
--shortlist` measures this), so the reranker has a correct section in front of it almost
every time. Shortlists of 10 and 30 are compared in results/table2_depth10.md and
table2_depth30.md.

The reranker can read the section alone, or the section with its header
(dataset.text_with_header). Table 2 runs both.

The cross-encoder is a transformer, so like MiniLM it runs in the library. Picking the
shortlist and sorting it by the new scores is ours.
"""
from sentence_transformers import CrossEncoder

from src.similarity import top_k

RERANKER = "cross-encoder/ms-marco-MiniLM-L6-v2"  # trained on Bing questions and the passages that answered them
DEPTH = 20


class RerankedSearch:
    def __init__(self, first_stage, name, depth=DEPTH, model_name=RERANKER):
        self.first_stage = first_stage  # a SemanticSearch, fitted on the sections
        self.name = name  # shown in the results tables
        self.depth = depth
        self.model = CrossEncoder(model_name, device="cpu")

    def fit(self, texts):
        """Keep the texts the reranker will read. Nothing can be prepared in advance:
        the cross-encoder needs the question, so all its work happens at search time."""
        self.texts = texts
        return self

    def search(self, query, k=3):
        shortlist = [i for i, _ in self.first_stage.search(query, self.depth)]
        pairs = [(query, self.texts[i]) for i in shortlist]
        # One score per pair. It is the model's raw output, not a cosine: there is no
        # fixed range, higher means more relevant, below 0 means it leans "not relevant".
        scores = self.model.predict(pairs).tolist()
        best = top_k(scores, k)  # (position in the shortlist, score), best first
        return [(shortlist[position], score) for position, score in best]
