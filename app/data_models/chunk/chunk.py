from uuid import uuid4


class Chunk:
    def __init__(
        self,
        document_id: str,
        content: str,
        chunk_index: int,
        metadata: dict = None,
        chunk_id: str = None
    ):
        # Generate a unique identifier if one is not provided
        self.chunk_id = chunk_id or str(uuid4())

        # Store the identifier of the source document
        self.document_id = document_id

        # Store the text content of the chunk
        self.content = content

        # Store the position of the chunk in the original document
        self.chunk_index = chunk_index

        # Store additional information about the chunk
        self.metadata = metadata if metadata is not None else {}

        # Store the generated embedding after vectorization
        self.embedding = None
