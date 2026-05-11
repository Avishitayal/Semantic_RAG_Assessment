from app.benchmark import RetrievalBenchmark
from app.dataset import DatasetLoader
from app.embeddings import MockTextEmbeddingModel
from app.retriever import RetrievalEngine
from app.vector_store import VectorStore


def main():

    # ---------------------------------------------------
    # Load dataset
    # ---------------------------------------------------
    loader = DatasetLoader("data/technical_docs.txt")

    documents = loader.load_documents()

    chunks = loader.chunk_documents(documents)

    # ---------------------------------------------------
    # Generate embeddings
    # ---------------------------------------------------
    embedding_model = MockTextEmbeddingModel()

    embeddings = embedding_model.get_embeddings(chunks)

    # ---------------------------------------------------
    # Initialize vector store
    # ---------------------------------------------------
    vector_store = VectorStore(
        embedding_dimension=embeddings.shape[1]
    )

    vector_store.add_documents(
        documents=chunks,
        embeddings=embeddings
    )

    # ---------------------------------------------------
    # Initialize retrieval engine
    # ---------------------------------------------------
    retrieval_engine = RetrievalEngine(
        vector_store=vector_store
    )

    # ---------------------------------------------------
    # Run benchmark
    # ---------------------------------------------------
    benchmark = RetrievalBenchmark(
        retrieval_engine=retrieval_engine
    )

    benchmark_results = benchmark.run_benchmark()

    # ---------------------------------------------------
    # Save JSON report
    # ---------------------------------------------------
    benchmark.save_json_report(
        benchmark_results=benchmark_results,
        output_path=(
            "benchmark_results/"
            "benchmark_results.json"
        )
    )

    # ---------------------------------------------------
    # Save markdown report
    # ---------------------------------------------------
    benchmark.save_markdown_report(
        benchmark_results=benchmark_results,
        output_path=(
            "benchmark_results/"
            "retrieval_benchmark.md"
        )
    )

    print("\nBenchmark completed successfully.")

    print(
        "\nGenerated Files:"
    )

    print(
        "- benchmark_results/benchmark_results.json"
    )

    print(
        "- benchmark_results/retrieval_benchmark.md"
    )


if __name__ == "__main__":
    main()