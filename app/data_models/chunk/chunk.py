from uuid import uuid4
from app.data_models.data_model_base import DataModelBase


class Chunk(DataModelBase):
    def __init__(self, document_id: str, content: str, chunk_index: int, metadata: dict = None, chunk_id: str = None):
        # Generate a unique identifier if one is not provided
        self.chunk_id = chunk_id or str(uuid4())

        # Initialize the common data model properties
        super().__init__(content=content, metadata=metadata)

        # Store the identifier of the source document
        self.document_id = document_id

        # Store the position of the chunk in the original document
        self.chunk_index = chunk_index

        # Store the generated embedding after vectorization
        self.embedding = None

    @property
    def id(self) -> str:
        # Return the chunk identifier
        return self.chunk_id