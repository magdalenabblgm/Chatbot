import ollama
from app.embeddings.embedding_model_base import EmbeddingModelBase


class EmbeddingModel(EmbeddingModelBase):
    def __init__(self, model_name: str = "nomic-embed-text", dimension: int = 768, base_url: str = "http://localhost:11434"):
        # Store the name of the embedding model
        self._model_name = model_name

        # Store the expected dimension of the embedding vectors
        self._dimension = dimension

        # Create the Ollama client used for embedding generation
        self._client = ollama.Client(host=base_url)

    def embed(self, text: str) -> list[float]:
        # Generate an embedding vector for the given text
        response = self._client.embed(model=self._model_name, input=text)

        # Get the generated embedding vector
        embedding = response.embeddings[0]

        # Return the embedding vector
        return embedding

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        # Return an empty list when there are no texts to process
        if not texts:
            return []

        # Generate embedding vectors for all provided texts
        response = self._client.embed(model=self._model_name, input=texts)

        # Get the generated embedding vectors
        embeddings = response.embeddings

        # Return the embedding vectors
        return embeddings

    def get_dimension(self) -> int:
        # Return the configured embedding dimension
        return self._dimension