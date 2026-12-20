from abc import ABC, abstractmethod


class EmbeddingModelBase(ABC):
    @abstractmethod
    def embed(self, text: str) -> list[float]:
        # Generate an embedding vector for a single text
        pass

    @abstractmethod
    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        # Generate embedding vectors for multiple texts
        pass

    @abstractmethod
    def get_dimension(self) -> int:
        # Return the dimension of the generated embedding vectors
        pass