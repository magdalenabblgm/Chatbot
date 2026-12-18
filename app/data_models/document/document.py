from uuid import uuid4


class Document:
    def __init__(
        self,
        content: str,
        source_path: str,
        document_type: str,
        metadata: dict = None,
        document_id: str = None
    ):
        # Generate a unique identifier if one is not provided
        self.document_id = document_id or str(uuid4())

        # Store the extracted and normalized document content
        self.content = content

        # Store the path to the original source file
        self.source_path = source_path

        # Store the original file format, such as pdf, docx or md
        self.document_type = document_type

        # Store additional information about the document
        self.metadata = metadata if metadata is not None else {}
