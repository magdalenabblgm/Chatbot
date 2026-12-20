
from pathlib import Path
from pypdf import PdfReader
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorText(ExtractorBase):
    # Define the file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".txt", ".md", ".mdx", ".pdf"}

    def supports(self, source_path: str) -> bool:
        # Check whether the file extension belongs to the supported formats
        file_extension = Path(source_path).suffix.lower()

        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension
        file_extension = file_path.suffix.lower()

        # Extract text from PDF documents
        if file_extension == ".pdf":
            reader = PdfReader(source_path)

            # Create a list to store the text from each page
            pages = []

            # Extract text from every PDF page
            for page_number, page in enumerate(reader.pages, start=1):
                page_text = page.extract_text() or ""

                if page_text.strip():
                    page_content = f"Page {page_number}\n{page_text}"
                    pages.append(page_content)

            # Combine the text from all pages
            content = "\n\n".join(pages)

            # Store PDF metadata
            metadata = {
                "file_name": file_path.name,
                "page_count": len(reader.pages)
            }

        else:
            # Read the content of a text-based file
            content = file_path.read_text(encoding="utf-8")

            # Store text file metadata
            metadata = {
                "file_name": file_path.name,
                "file_size": file_path.stat().st_size
            }

        # Create a common Document object
        return Document(content=content, source_path=str(file_path), document_type=file_extension.lstrip("."), metadata=metadata)
