from typing import Dict, List

from app.embeddings import MockTextEmbeddingModel
from app.query_expander import MockGenerativeModel
from app.vector_store import VectorStore


class RetrievalEngine:
    """
    Handles Strategy A and Strategy B retrieval workflows.
    """

    def __init__(
        self,
        vector_store: VectorStore
    ):

        self.vector_store = vector_store

        self.embedding_model = MockTextEmbeddingModel()

        self.generative_model = MockGenerativeModel()

    def raw_vector_search(
        self,
        query: str,
        top_k: int = 3
    ) -> List[Dict]:
        """
        Strategy A:
        Direct embedding search.
        """

        query_embedding = self.embedding_model.get_embeddings(
            [query]
        )

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results

    def expanded_vector_search(
        self,
        query: str,
        top_k: int = 3
    ) -> Dict:
        """
        Strategy B:
        Query expansion + semantic search.
        """

        expanded_query = self.generative_model.generate_content(
            query
        )

        expanded_embedding = self.embedding_model.get_embeddings(
            [expanded_query]
        )

        results = self.vector_store.search(
            query_embedding=expanded_embedding,
            top_k=top_k
        )

        return {
            "expanded_query": expanded_query,
            "results": results
        }