"""
rag/retriever.py
TF-IDF retrieval engine over the CineMind knowledge base.
"""
import json
import math
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


KB_PATH = Path(__file__).parent.parent / "data" / "knowledge_base.json"


class Retriever:
    def __init__(self, kb_path: Path = KB_PATH):
        with open(kb_path, "r", encoding="utf-8") as f:
            self.kb = json.load(f)

        # Build a rich text representation of each document
        self.docs = [self._doc_text(item) for item in self.kb]

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english",
            max_features=8000,
        )
        self.matrix = self.vectorizer.fit_transform(self.docs)

    def _doc_text(self, item: dict) -> str:
        parts = [
            item["title"],
            item["director"],
            str(item["year"]),
            " ".join(item["genre"]),
            " ".join(item["mood"]),
            item["desc"],
        ]
        return " ".join(parts)

    def retrieve(self, query: str, top_k: int = 5) -> list[dict]:
        """Return top_k most relevant items with a similarity score."""
        q_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(q_vec, self.matrix).flatten()
        top_indices = np.argsort(scores)[::-1][:top_k]
        results = []
        for idx in top_indices:
            if scores[idx] > 0:
                results.append({**self.kb[idx], "score": float(scores[idx])})
        return results


# Singleton — imported once and reused across requests
_retriever = None


def get_retriever() -> Retriever:
    global _retriever
    if _retriever is None:
        _retriever = Retriever()
    return _retriever
