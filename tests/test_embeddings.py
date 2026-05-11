from app.embeddings import MockTextEmbeddingModel


def test_embedding_generation():

    model = MockTextEmbeddingModel()

    texts = [
        "Distributed systems improve scalability."
    ]

    embeddings = model.get_embeddings(texts)

    assert embeddings.shape[0] == 1
    assert embeddings.shape[1] > 0