
from pathlib import Path
from pypdf import PdfReader
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorText(ExtractorBase):
    # Define the file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".txt", ".md", ".mdx", ".pdf"}

    def supports(self, source_path: str) -> bool:
        # Convert the file path into a Path object to access its properties
        file_path = Path(source_path)

        # Get the file extension and convert it to lowercase
        file_extension = file_path.suffix.lower()

        # Check whether the file extension belongs to the supported formats
        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension in lowercase
        file_extension = file_path.suffix.lower()

        # Check whether the source file is a PDF document
        if file_extension == ".pdf":
            # Open the PDF document and read its structure
            reader = PdfReader(source_path)

            # Create a list to store the extracted text from each page
            pages = []

            # Iterate through all PDF pages and keep track of their page numbers
            for page_number, page in enumerate(reader.pages, start=1):
                # Extract the text content from the current page
                # Return an empty string if no text can be extracted
                page_text = page.extract_text() or ""

                # Skip pages that do not contain any meaningful text
                if page_text.strip():
                    # Add the page number together with its extracted text
                    pages.append(f"Page {page_number}\n{page_text}")

            # Combine the text from all pages into one string
            # Keep an empty line between pages to preserve readability
            content = "\n\n".join(pages)

            # Store metadata specific to the PDF document
            metadata = {
                "file_name": file_path.name,
                "page_count": len(reader.pages)
            }

        else:
            # Read the entire content of a text-based file
            # Use UTF-8 encoding to correctly handle different characters
            content = file_path.read_text(encoding="utf-8")

            # Store metadata specific to the text file
            metadata = {
                "file_name": file_path.name,
                "file_size": file_path.stat().st_size
            }

        # Create a Document object using the extracted content and metadata
        # This ensures that all extractors return the same common data model
        return Document(
            content=content,
            source_path=str(file_path),
            document_type=file_extension.lstrip("."),
            metadata=metadata
        )
