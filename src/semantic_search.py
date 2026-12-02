"""System B: semantic search with the pretrained model all-MiniLM-L6-v2.

The library (sentence-transformers) runs the transformer, the one part we don't write
ourselves: it splits a text into word pieces ("exporters" -> "export", "##ers"), cuts it
after 256 pieces, and passes the pieces through MiniLM's 6 layers. That gives one vector
of 384 numbers per word piece.

The rest is ours: average the word-piece vectors into one vector per text, compare the
question's vector with every section's using cosine similarity, and rank.
"""
from sentence_transformers import SentenceTransformer

from src.similarity import cosine_similarity, top_k

MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def average(vectors):
    """The average of several vectors, number by number ("mean pooling").

        average([[1, 2], [3, 6]]) = [2, 4]

    zip(*vectors) groups the 1st numbers of every vector together, then the 2nd, and so on.
    """
    return [sum(numbers) / len(vectors) for numbers in zip(*vectors)]


class SemanticSearch:
    def __init__(self, model_name=MODEL, name="MiniLM"):
        self.name = name  # shown in the results tables
        self.model = SentenceTransformer(model_name, device="cpu")

    def embed(self, texts):
        """One vector (a list of 384 numbers) per text."""
        pieces_per_text = self.model.encode(list(texts), output_value="token_embeddings")
        return [average(pieces.tolist()) for pieces in pieces_per_text]

    def fit(self, texts):
        """Embed every section once, before any question is asked."""
        self.vectors = self.embed(texts)
        return self

    def scores(self, query):
        """The question's cosine similarity with every section, in collection order."""
        question = self.embed([query])[0]
        return [cosine_similarity(question, section) for section in self.vectors]

    def search(self, query, k=3):
        return top_k(self.scores(query), k)
