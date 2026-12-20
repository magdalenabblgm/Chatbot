
from app.data_models.chunk import Chunk
from app.data_models.document import Document


class Chunker:
    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):
        # Store the maximum number of characters allowed in one chunk
        self.chunk_size = chunk_size

        # Store the number of characters repeated between consecutive chunks
        self.chunk_overlap = chunk_overlap

        # Validate the configuration to prevent invalid chunk boundaries
        if self.chunk_size <= 0:
            raise ValueError("chunk_size must be greater than 0")

        if self.chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative")

        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size")

    def chunk(self, document: Document) -> list[Chunk]:
        # Store the resulting chunks in the order they appear in the document
        chunks = []

        # Keep the original document content
        content = document.content

        # Skip documents that contain no meaningful content
        if not content or not content.strip():
            return chunks

        # Start from the first character of the document
        start = 0

        # Track the position of each chunk inside the document
        chunk_index = 0

        # Continue until all document content has been processed
        while start < len(content):
            # Calculate the end position without exceeding the chunk size
            end = min(start + self.chunk_size, len(content))

            # Extract the current part of the document
            chunk_content = content[start:end].strip()

            # Create a Chunk object linked to the source document
            if chunk_content:
                chunk = Chunk(
                    document_id=document.document_id,
                    content=chunk_content,
                    chunk_index=chunk_index,
                    metadata={
                        "source_path": document.source_path,
                        "document_type": document.document_type,
                        "start_char": start,
                        "end_char": end
                    }
                )

                # Add the new chunk to the result
                chunks.append(chunk)

                # Move to the next chunk position
                chunk_index += 1

            # Stop when the end of the document has been reached
            if end >= len(content):
                break

            # Move forward while preserving the configured overlap
            start = end - self.chunk_overlap

        # Return all chunks created from the document
        return chunks
