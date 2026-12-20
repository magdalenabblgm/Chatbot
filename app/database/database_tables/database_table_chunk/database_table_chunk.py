from app.database.database_tables.database_table_base import DatabaseTableBase


class DatabaseTableChunk(DatabaseTableBase):
    def save(self, chunk) -> None:
        # Save the chunk in the chunks table
        pass

    def get_by_id(self, chunk_id: str):
        # Retrieve a chunk by its identifier
        pass

    def delete(self, chunk_id: str) -> bool:
        # Delete a chunk by its identifier
        pass

    def save_batch(self, chunks: list) -> None:
        # Save multiple chunks in the chunks table
        pass

    def get_by_document_id(self, document_id: str):
        # Retrieve all chunks belonging to a document
        pass

    def search_similar(self, embedding: list[float], top_k: int = 5):
        # Retrieve the most similar chunks using vector similarity
        pass

    def delete_by_document_id(self, document_id: str) -> int:
        # Delete all chunks belonging to a document
        pass