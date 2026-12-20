
from pathlib import Path
from markitdown import MarkItDown
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorOffice(ExtractorBase):
    # Define all Office file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".docx", ".xlsx", ".pptx"}

    def __init__(self):
        # Create the converter used for all supported Office formats
        self.converter = MarkItDown()

    def supports(self, source_path: str) -> bool:
        # Check whether the file belongs to a supported Office format
        file_extension = Path(source_path).suffix.lower()

        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the Office document into Markdown text
        result = self.converter.convert(source_path)

        # Get the extracted text
        content = result.text_content

        # Store basic information about the source file
        file_path = Path(source_path)

        metadata = {
            "file_name": file_path.name
        }

        # Create a common Document object
        return Document(content=content, source_path=str(file_path), document_type=file_path.suffix.lower().lstrip("."), metadata=metadata)
