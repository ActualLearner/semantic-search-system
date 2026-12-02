"""Which systems each results table compares, and what text each one reads.

Table 1: the two systems the task asks for, on the sections' own text.
Table 2: the improvement. Every row changes one thing from table 1, so each change can
be measured on its own. MiniLM is the baseline every row is compared with.
"""
from src.dataset import document_text, text_with_header
from src.hybrid import HybridSearch
from src.keyword_search import KeywordSearch
from src.rerank import DEPTH, RerankedSearch
from src.semantic_search import SemanticSearch

RERANKED = "MiniLM + reranker (with headers)"  # the improvement
RERANKED_CONTROL = "MiniLM + reranker (section only)"  # the same, without the header


def table1(articles):
    """(system, the texts it reads) pairs, not fitted yet."""
    sections = [document_text(a) for a in articles]
    return [(KeywordSearch(), sections), (SemanticSearch(), sections)]


def table2(articles, depth=DEPTH):
    """(system, the texts it reads) pairs, not fitted yet. Fit them in this order:
    the rerankers and the hybrid use the fitted MiniLM and TF-IDF."""
    sections = [document_text(a) for a in articles]
    with_headers = [text_with_header(a) for a in articles]
    tfidf, minilm = KeywordSearch(), SemanticSearch()
    return [
        (tfidf, sections),
        (minilm, sections),
        # The header written into the text each system indexes.
        (KeywordSearch(name="TF-IDF (with headers)"), with_headers),
        (SemanticSearch(name="MiniLM (with headers)"), with_headers),
        # MiniLM's shortlist, re-ordered by a cross-encoder that reads either the section
        # only (the control) or the section with its header (the improvement).
        (RerankedSearch(minilm, RERANKED_CONTROL, depth), sections),
        (RerankedSearch(minilm, RERANKED, depth), with_headers),
        # Hybrid search: the TF-IDF and MiniLM rankings merged.
        (HybridSearch([tfidf, minilm]), sections),
    ]
