from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    """
    Singleton embedding model.
    Loads only once.
    """

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def encode(self, texts):

        if isinstance(texts, str):
            texts = [texts]

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings


# Global embedding model
embedding_model = EmbeddingModel()