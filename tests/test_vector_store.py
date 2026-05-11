from app.embeddings import MockTextEmbeddingModel
from app.vector_store import VectorStore


def test_vector_store_search():

    documents = [
        "Autoscaling handles traffic spikes.",
        "Redis improves caching performance.",
        "Kafka processes asynchronous workloads."
    ]

    embedding_model = MockTextEmbeddingModel()

    embeddings = embedding_model.get_embeddings(documents)

    vector_store = VectorStore(
        embedding_dimension=embeddings.shape[1]
    )

    vector_store.add_documents(
        documents=documents,
        embeddings=embeddings
    )

    query = "How does the system manage traffic surges?"

    query_embedding = embedding_model.get_embeddings([query])

    results = vector_store.search(
        query_embedding=query_embedding,
        top_k=1
    )

    assert len(results) == 1

    top_document = results[0]["document"]

    assert "Autoscaling" in top_document