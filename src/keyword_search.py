"""System A: keyword search with TF-IDF, written by hand.

It follows scikit-learn's TfidfVectorizer defaults, so it is the standard version
(tests/test_keyword_search.py checks that the scores are the same):
- lowercase; a word is 2 or more letters, digits or "_" in a row
  ("FXD/01/2024" becomes "fxd", "01", "2024")
- no common words ("the", "of") are removed
- TF  = how many times the word appears in the section
- IDF = ln((1 + number of sections) / (1 + sections that contain the word)) + 1
- a section's vector = TF x IDF for each of its words
- score = cosine similarity between the question's vector and the section's
"""
import math
import re

from src.similarity import cosine_similarity, top_k

WORD = re.compile(r"(?u)\b\w\w+\b")  # scikit-learn's default word pattern


def words(text):
    """'Exporters may retain 50%' -> ['exporters', 'may', 'retain', '50']"""
    return WORD.findall(text.lower())


def count(items):
    """How many times each item appears: ['a', 'b', 'a'] -> {'a': 2, 'b': 1}"""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


class KeywordSearch:
    def __init__(self, name="TF-IDF"):
        self.name = name  # shown in the results tables

    def fit(self, texts):
        """Work out each word's IDF from the sections, then make every section's TF-IDF vector."""
        sections = [count(words(text)) for text in texts]
        n = len(sections)

        # In how many sections does each word appear? (a section counts once per word)
        sections_with = count(word for section in sections for word in section)

        # Rare words get a high IDF, common ones a low IDF. With our 643 sections:
        # a word in 12 sections gets 4.90, a word in 600 sections gets 1.07.
        self.idf = {word: math.log((1 + n) / (1 + df)) + 1 for word, df in sections_with.items()}

        self.vectors = [self.tfidf(section) for section in sections]
        return self

    def tfidf(self, word_counts):
        """A TF-IDF vector, stored as {word: TF x IDF}.

        A full vector has one number per word in the vocabulary (3,696 here), and almost
        all of them are 0, so we store only the words the text contains. A question word
        that no section contains has no IDF and is left out: it can't match anything.
        """
        return {word: tf * self.idf[word] for word, tf in word_counts.items() if word in self.idf}

    def scores(self, query):
        """The question's cosine similarity with every section, in collection order."""
        question = self.tfidf(count(words(query)))
        return [cosine_similarity(question, section) for section in self.vectors]

    def search(self, query, k=3):
        return top_k(self.scores(query), k)
