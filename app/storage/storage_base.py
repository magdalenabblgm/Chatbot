
from abc import ABC, abstractmethod
from app.data_models.document.document import Document
from app.data_models.chunk.chunk import Chunk


class StorageBase(ABC):

    @abstractmethod
    def add_document(self, document: Document, chunks: list[Chunk]) -> None:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def get_document(self, document_id: str) -> Document | None:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def list_documents(self) -> list[Document]:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def delete_document(self, document_id: str) -> bool:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def get_chunks(self, document_id: str) -> list[Chunk]:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def similarity_search(self, embedding: list[float], limit: int = 5) -> list[Chunk]:
        raise NotImplementedError("Must be implemented")
