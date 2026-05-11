from typing import List

import numpy as np
from sentence_transformers import SentenceTransformer

from app.config import EMBEDDING_MODEL_NAME


class MockTextEmbeddingModel:
    """
    Mock implementation of Vertex AI TextEmbeddingModel.
    Uses sentence-transformers locally.
    """

    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    def get_embeddings(self, texts: List[str]) -> np.ndarray:
        """
        Generate normalized embeddings.
        """

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings