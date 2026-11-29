"""System B: semantic search with a pretrained sentence-transformers model.

Steps, as in the training: encode every document once, encode the query with the
same model (so both live in one vector space), score by cosine similarity, rank.
"""
from sentence_transformers import SentenceTransformer

from src.ranking import top_k

MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # 384 numbers per text; reads at most 256 tokens


class SemanticSearch:
    name = "MiniLM"

    def __init__(self, model_name=MODEL):
        self.model = SentenceTransformer(model_name, device="cpu")

    def _encode(self, texts):
        # Normalised vectors: cosine similarity becomes a plain dot product.
        return self.model.encode(texts, normalize_embeddings=True, convert_to_numpy=True)

    def fit(self, texts):
        self.matrix = self._encode(list(texts))
        return self

    def scores(self, query):
        """Cosine similarity between the query and every document."""
        return self.matrix @ self._encode([query])[0]

    def search(self, query, k=3):
        return top_k(self.scores(query), k)
