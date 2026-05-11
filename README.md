# Semantic RAG Assessment — Context-Aware Retrieval Engine

## Overview

This project implements a local Retrieval-Augmented Generation (RAG) pipeline designed to simulate a production-grade semantic retrieval system.

The application demonstrates:

- Semantic document ingestion
- Local embedding generation
- Vector similarity search using FAISS
- Query expansion using a mocked Generative AI model
- Benchmark comparison between:
  - Strategy A — Raw Vector Search
  - Strategy B — AI-Enhanced Retrieval

The system is modular, testable, and structured to mirror enterprise Retrieval-Augmented Generation architectures.

---

# Architecture

```text
                           ┌────────────────────┐
                           │   User Query       │
                           └─────────┬──────────┘
                                     │
                   ┌─────────────────┴─────────────────┐
                   │                                   │
                   ▼                                   ▼

        ┌────────────────────┐            ┌─────────────────────────┐
        │ Strategy A         │            │ Strategy B              │
        │ Raw Vector Search  │            │ AI-Enhanced Retrieval   │
        └─────────┬──────────┘            └──────────┬──────────────┘
                  │                                   │
                  ▼                                   ▼
        ┌────────────────────┐            ┌─────────────────────────┐
        │ Query Embedding    │            │ Query Expansion Model   │
        └─────────┬──────────┘            └──────────┬──────────────┘
                  │                                   │
                  ▼                                   ▼
        ┌────────────────────┐            ┌─────────────────────────┐
        │ FAISS Vector Store │◄──────────►│ Expanded Query Embedding│
        └─────────┬──────────┘            └─────────────────────────┘
                  │
                  ▼
        ┌────────────────────┐
        │ Top-K Retrieval    │
        └────────────────────┘
```

---

# Features

## Semantic Retrieval
Uses sentence-transformers embeddings with FAISS vector similarity search.

## AI Query Expansion
Implements a mocked GenerativeModel to rewrite user queries into semantically richer representations.

## Benchmarking Framework
Compares:
- Raw embedding search
- AI-enhanced semantic retrieval

across multiple complex technical queries.

## Production-Oriented Design
The codebase follows modular architecture patterns commonly used in enterprise GenAI systems.

---

# Tech Stack

| Component | Technology |
|---|---|
| Embedding Model | sentence-transformers |
| Vector Database | FAISS |
| Retrieval Engine | Custom Python |
| Query Expansion | Mock GenerativeModel |
| Testing | pytest |
| Similarity Metric | Cosine Similarity |

---

# Project Structure

```text
semantic-rag-assessment/
│
├── app/
│   ├── benchmark.py
│   ├── config.py
│   ├── dataset.py
│   ├── embeddings.py
│   ├── query_expander.py
│   ├── retriever.py
│   ├── vector_store.py
│   └── main.py
│
├── benchmark_results/
│   ├── benchmark_results.json
│   └── retrieval_benchmark.md
│
├── data/
│   └── technical_docs.txt
│
├── tests/
│   ├── test_benchmark.py
│   ├── test_embeddings.py
│   ├── test_retrieval.py
│   └── test_vector_store.py
│
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Avishitayal/Semantic_RAG_Assessment.git
```

## Navigate to Project

```bash
cd Semantic_RAG_Assessment
```

---

# Create Virtual Environment

## Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
python -m app.main
```

---

# Run Tests

```bash
pytest
```

---

# Benchmarking

The benchmark compares two retrieval strategies:

| Strategy | Description |
|---|---|
| Strategy A | Direct semantic vector search |
| Strategy B | Query expansion + semantic vector search |

---

# Example Benchmark Query

## Input Query

```text
How does the system handle peak load?
```

## Expanded Query

```text
How does the platform manage traffic spikes,
autoscaling, high concurrency, sudden workload surges,
and increased request volume?
```

---

# Similarity Metric Choice

## Why Cosine Similarity?

This implementation uses cosine similarity rather than Euclidean distance.

### Reasoning

Sentence-transformer embeddings encode semantic meaning primarily through vector orientation rather than vector magnitude.

Cosine similarity:
- measures semantic alignment
- is scale invariant
- improves retrieval consistency
- performs better for semantic search tasks

---

# FAISS Configuration

The vector store uses:

```python
faiss.IndexFlatIP
```

Embeddings are normalized before indexing.

Inner product over normalized vectors becomes cosine similarity.

This mirrors production retrieval systems commonly used in semantic search pipelines.

---

# Benchmark Output

Generated benchmark artifacts:

```text
benchmark_results/
├── benchmark_results.json
└── retrieval_benchmark.md
```

---

# Example Retrieval Comparison

| Query | Strategy A | Strategy B |
|---|---|---|
| Peak Load Handling | Generic traffic retrieval | Autoscaling + workload surge retrieval |
| Reliability During Failures | Partial resiliency match | Failover + replication retrieval |
| Async Workloads | Queue retrieval | Queue + stream processing retrieval |

---

# Production Migration to Vertex AI

This local implementation can be migrated to Google Cloud Vertex AI with minimal architectural changes.

| Local Component | Vertex AI Equivalent |
|---|---|
| sentence-transformers | textembedding-gecko |
| FAISS | Vertex AI Matching Engine |
| MockGenerativeModel | Gemini / GenerativeModel |
| Local Retrieval Engine | Vertex Vector Search Endpoint |

---

# Production Scaling Considerations

## Approximate Nearest Neighbor Search

Current implementation:
- Exact vector search (`IndexFlatIP`)

Production systems typically use:
- IVF
- HNSW
- Product Quantization
- ScaNN

for lower latency at scale.

---

# Metadata Filtering

Production retrieval systems commonly support:
- tenant filtering
- document type filtering
- jurisdiction filtering
- timestamp filtering
- security filtering

---

# Hybrid Retrieval

Enterprise RAG systems often combine:
- semantic vector retrieval
- keyword/BM25 retrieval

to improve precision for:
- identifiers
- exact phrases
- codes
- numerical values

---

# Reranking Layer

Typical enterprise retrieval architecture:

```text
Vector Search
    ↓
Top 50 Results
    ↓
Cross-Encoder Reranker
    ↓
Top 5 Final Results
```

Common rerankers:
- Cohere Rerank
- BGE Reranker
- Cross Encoder Models

---

# Testing

The project includes automated tests for:

- Embedding generation
- FAISS vector indexing
- Semantic retrieval
- Query expansion
- Benchmark execution

Run all tests:

```bash
pytest
```

---

# Key Learnings

This project demonstrates:

- Semantic search fundamentals
- Vector database indexing
- Retrieval-Augmented Generation workflows
- Query expansion techniques
- Benchmark-driven retrieval evaluation
- Production-oriented GenAI architecture

---

# Conclusion

This implementation provides a complete local semantic retrieval pipeline with:

- vector embeddings
- semantic vector search
- AI-enhanced query expansion
- retrieval benchmarking
- modular production-style architecture

The system mirrors foundational concepts used in enterprise Retrieval-Augmented Generation platforms and can be extended into scalable cloud-native retrieval systems.