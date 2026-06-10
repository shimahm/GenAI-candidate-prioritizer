"""Lightweight semantic retrieval module.

This module uses TF-IDF similarity as a local and simple alternative to
deep embedding models. In a future version, this can be replaced by
OpenAI/Azure embeddings plus FAISS or ChromaDB.
"""

from typing import List, Dict
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeRetriever:
    """Retrieve relevant knowledge-base documents using semantic similarity."""

    def __init__(self, knowledge_base: pd.DataFrame):
        self.knowledge_base = knowledge_base.copy()
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.document_matrix = self.vectorizer.fit_transform(self.knowledge_base["text"])

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """Return top-k most relevant knowledge documents for a query."""
        query_vector = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, self.document_matrix).flatten()

        top_indices = similarities.argsort()[::-1][:top_k]

        results = []
        for idx in top_indices:
            row = self.knowledge_base.iloc[idx]
            results.append({
                "doc_id": row["doc_id"],
                "title": row["title"],
                "text": row["text"],
                "similarity": float(similarities[idx])
            })

        return results
