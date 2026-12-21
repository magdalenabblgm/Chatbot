from app.repository.github_repo_loader import GitHubRepoLoader
from app.repository.file_discovery import FileDiscovery
from app.extractor.extractor_coordinator import ExtractorCoordinator
from app.chunking.chunker import Chunker
from app.embeddings.embedding_model.embedding_model import EmbeddingModel
from app.database.database_tables.database_table_document.database_table_document import DatabaseTableDocument
from app.database.database_tables.database_table_chunk.database_table_chunk import DatabaseTableChunk


class CoordinatorValidation:
    def __init__(self, embedding_dimension: int = 768):
        # Store the expected embedding dimension
        self._embedding_dimension = embedding_dimension

    def validate_dependencies(self, github_repo_loader: GitHubRepoLoader, file_discovery: FileDiscovery, extractor_coordinator: ExtractorCoordinator, chunker: Chunker, embedding_model: EmbeddingModel, document_table: DatabaseTableDocument, chunk_table: DatabaseTableChunk) -> None:
        # Check whether the GitHub repository loader has the correct type
        if not isinstance(github_repo_loader, GitHubRepoLoader):
            raise TypeError("github_repo_loader must be an instance of GitHubRepoLoader")

        # Check whether the file discovery component has the correct type
        if not isinstance(file_discovery, FileDiscovery):
            raise TypeError("file_discovery must be an instance of FileDiscovery")

        # Check whether the extractor coordinator has the correct type
        if not isinstance(extractor_coordinator, ExtractorCoordinator):
            raise TypeError("extractor_coordinator must be an instance of ExtractorCoordinator")

        # Check whether the chunker has the correct type
        if not isinstance(chunker, Chunker):
            raise TypeError("chunker must be an instance of Chunker")

        # Check whether the embedding model has the correct type
        if not isinstance(embedding_model, EmbeddingModel):
            raise TypeError("embedding_model must be an instance of EmbeddingModel")

        # Check whether the document table has the correct type
        if not isinstance(document_table, DatabaseTableDocument):
            raise TypeError("document_table must be an instance of DatabaseTableDocument")

        # Check whether the chunk table has the correct type
        if not isinstance(chunk_table, DatabaseTableChunk):
            raise TypeError("chunk_table must be an instance of DatabaseTableChunk")

    def validate_repository_url(self, repository_url: str) -> None:
        # Check whether the repository URL is provided
        if not repository_url or not repository_url.strip():
            raise ValueError("Repository URL cannot be empty")

        # Check whether the URL uses the HTTPS protocol
        if not repository_url.startswith("https://"):
            raise ValueError("Repository URL must use HTTPS")

        # Check whether the URL points to GitHub
        if not repository_url.startswith("https://github.com/"):
            raise ValueError("Repository URL must point to GitHub")

        # Check whether the repository name is provided
        repository_path = repository_url.removeprefix("https://github.com/").strip("/")

        if not repository_path or len(repository_path.split("/")) < 2:
            raise ValueError("Repository URL must contain an owner and repository name")

    def validate_chunks(self, chunks: list) -> None:
        # Check whether every chunk contains meaningful content
        for chunk in chunks:
            if not chunk.content or not chunk.content.strip():
                raise ValueError("Chunk content cannot be empty")

    def validate_embeddings(self, chunks: list, embeddings: list) -> None:
        # Check whether the number of embeddings matches the number of chunks
        if len(chunks) != len(embeddings):
            raise ValueError("Number of embeddings must match number of chunks")

        # Check whether every embedding has the expected dimension
        for embedding in embeddings:
            if len(embedding) != self._embedding_dimension:
                raise ValueError("Embedding dimension does not match the configured dimension")

            # Check whether the embedding contains valid numeric values
            for value in embedding:
                if not isinstance(value, (int, float)):
                    raise ValueError("Embedding values must be numeric")