from uuid import uuid4
from app.data_models.data_model_base import DataModelBase


class Document(DataModelBase):
    def __init__(self, content: str, source_path: str, document_type: str, metadata: dict = None, document_id: str = None):
        # Generate a unique identifier if one is not provided
        self.document_id = document_id or str(uuid4())

        # Initialize the common data model properties
        super().__init__(content=content, metadata=metadata)

        # Store the path to the original source file
        self.source_path = source_path

        # Store the original file format, such as pdf, docx or md
        self.document_type = document_type

    @property
    def id(self) -> str:
        # Return the document identifier
        return self.document_id