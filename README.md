# Semantic RAG Assessment — Context-Aware Retrieval Engine

## Overview

This project implements a local Retrieval-Augmented Generation (RAG) pipeline
designed to simulate production-grade semantic retrieval workflows.

The system demonstrates:

- Semantic document ingestion
- Local embedding generation
- Vector similarity search using FAISS
- Query expansion using a mocked Generative AI model
- Benchmark comparison between:
  - Strategy A — Raw Vector Search
  - Strategy B — AI-Enhanced Retrieval

The implementation is intentionally modular and production-oriented.

---

# Architecture

```text
User Query
    │
    ├── Strategy A
    │      └── Direct Embedding Search
    │
    └── Strategy B
           ├── Query Expansion
           ├── Expanded Query Embedding
           └── Semantic Vector Search

Documents
    └── Chunking
          └── Embeddings
                └── FAISS Vector Store