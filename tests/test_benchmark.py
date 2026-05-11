from app.benchmark import RetrievalBenchmark
from app.embeddings import MockTextEmbeddingModel
from app.retriever import RetrievalEngine
from app.vector_store import VectorStore


def test_benchmark_execution():

    documents = [
        "Autoscaling handles traffic spikes.",
        "Kafka processes asynchronous workloads.",
        "Replication improves fault tolerance."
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

    benchmark = RetrievalBenchmark(
        retrieval_engine=retrieval_engine
    )

    results = benchmark.run_benchmark()

    assert len(results) == 3