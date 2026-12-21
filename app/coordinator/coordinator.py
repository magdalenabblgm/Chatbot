class Coordinator:
    def __init__(self, github_repo_loader, file_discovery, extractor_coordinator, chunker, embedding_model, document_table, chunk_table, validation):
            # Store the component responsible for validating ingestion data
            self._validation = validation
    
            # Validate the types of all injected dependencies
            self._validation.validate_dependencies(github_repo_loader, file_discovery, extractor_coordinator, chunker, embedding_model, document_table, chunk_table)
    
            # Store the component responsible for downloading GitHub repositories
            self._github_repo_loader = github_repo_loader
    
            # Store the component responsible for discovering repository files
            self._file_discovery = file_discovery
    
            # Store the component responsible for extracting document content
            self._extractor_coordinator = extractor_coordinator
    
            # Store the component responsible for splitting documents into chunks
            self._chunker = chunker
    
            # Store the component responsible for generating embeddings
            self._embedding_model = embedding_model
    
            # Store the component responsible for accessing the documents table
            self._document_table = document_table
    
            # Store the component responsible for accessing the chunks table
            self._chunk_table = chunk_table

            
    def ingest(self, repository_url: str) -> dict:
        # Validate the repository URL before downloading the repository
        self._validation.validate_repository_url(repository_url)

        # Download the GitHub repository to the local file system
        repository_path = self._github_repo_loader.load(repository_url)

        # Discover all files in the downloaded repository
        file_paths = self._file_discovery.discover(repository_path)

        # Initialize counters for the ingestion results
        processed_documents = 0
        processed_chunks = 0

        # Process each discovered file individually
        for file_path in file_paths:
            # Extract the file content and create a Document object
            document = self._extractor_coordinator.extract(str(file_path))

            # Split the document content into smaller Chunk objects
            chunks = self._chunker.chunk(document)

            # Validate the generated chunks
            self._validation.validate_chunks(chunks)

            # Save the document before saving its chunks
            self._document_table.save(document)

            # Generate embeddings only when chunks are available
            if chunks:
                # Collect the content of all chunks
                chunk_contents = []

                for chunk in chunks:
                    chunk_contents.append(chunk.content)

                # Generate embeddings for all chunks in the current document
                embeddings = self._embedding_model.embed_batch(chunk_contents)

                # Validate the generated embeddings
                self._validation.validate_embeddings(chunks, embeddings)

                # Assign each embedding to its corresponding chunk
                for index, chunk in enumerate(chunks):
                    chunk.embedding = embeddings[index]

                # Save all chunks belonging to the current document
                self._chunk_table.save_batch(chunks)

            # Update the number of processed documents and chunks
            processed_documents += 1
            processed_chunks += len(chunks)

        # Return a summary of the ingestion process
        return {
            "repository_path": str(repository_path),
            "discovered_files": len(file_paths),
            "processed_documents": processed_documents,
            "processed_chunks": processed_chunks
        }