from app.data_models.chunk import Chunk
from app.embeddings.embedding_model_base import EmbeddingModelBase
from app.database.database_tables.database_table_chunk.database_table_chunk import DatabaseTableChunk


class RetrieveRelevantChunks:
    def __init__(self, embedding_model: EmbeddingModelBase, chunk_table: DatabaseTableChunk, top_k: int = 5):
        # Store the embedding model used for query vectorization
        self._embedding_model = embedding_model

        # Store the component responsible for searching the chunks table
        self._chunk_table = chunk_table

        # Store the maximum number of relevant chunks to retrieve
        self._top_k = top_k

        # Validate the configured number of retrieved chunks
        if self._top_k <= 0:
            raise ValueError("top_k must be greater than 0")

    def retrieve(self, query: str) -> list[Chunk]:
        # Check whether the user query contains meaningful text
        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        # Generate an embedding vector for the user query
        query_embedding = self._embedding_model.embed(query)

        # Retrieve the most similar chunks from the database
        chunks = self._chunk_table.search_similar(query_embedding, self._top_k)

        # Return the retrieved chunks
        return chunks