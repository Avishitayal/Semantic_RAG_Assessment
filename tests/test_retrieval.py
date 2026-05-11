from app.embeddings import MockTextEmbeddingModel
from app.retriever import RetrievalEngine
from app.vector_store import VectorStore


def test_query_expansion_improves_retrieval():

    documents = [
        "Autoscaling handles sudden traffic spikes.",
        "Redis improves response caching.",
        "Kafka processes background workloads."
    ]

    embedding_model = MockTextEmbeddingModel()

    embeddings = embedding_model.get_embeddings(
        documents
    )

    vector_store = VectorStore(
        embedding_dimension=embeddings.shape[1]
    )

    vector_store.add_documents(
        documents=documents,
        embeddings=embeddings
    )

    retrieval_engine = RetrievalEngine(
        vector_store=vector_store
    )

    query = "How does the system handle peak load?"

    expanded_results = (
        retrieval_engine.expanded_vector_search(
            query=query,
            top_k=1
        )
    )

    top_document = expanded_results["results"][0]["document"]

    assert "Autoscaling" in top_document