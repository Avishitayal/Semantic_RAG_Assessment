from typing import List, Dict

import faiss
import numpy as np


class VectorStore:
    """
    FAISS-backed vector store for semantic retrieval.
    """

    def __init__(self, embedding_dimension: int):

        self.embedding_dimension = embedding_dimension

        # Cosine similarity using normalized embeddings
        self.index = faiss.IndexFlatIP(embedding_dimension)

        # Stores original text chunks
        self.documents: List[str] = []

    def add_documents(
        self,
        documents: List[str],
        embeddings: np.ndarray
    ) -> None:
        """
        Add embeddings and corresponding documents to FAISS index.
        """

        if len(documents) != len(embeddings):
            raise ValueError(
                "Documents and embeddings count mismatch."
            )

        self.index.add(embeddings.astype(np.float32))

        self.documents.extend(documents)

    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 3
    ) -> List[Dict]:
        """
        Perform semantic similarity search.
        """

        scores, indices = self.index.search(
            query_embedding.astype(np.float32),
            top_k
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            if idx == -1:
                continue

            results.append({
                "document": self.documents[idx],
                "score": float(score)
            })

        return results