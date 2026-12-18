
from pathlib import Path
from PIL import Image
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase
from app.extractor.ocr.extractor_ocr import ExtractorOCR


class ExtractorImage(ExtractorBase):
    # Define all image file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg"}

    def __init__(self, ocr_extractor: ExtractorOCR):
        # Store the OCR component used for text recognition
        # The OCR component is provided from outside instead of being created here
        self._ocr_extractor = ocr_extractor

    def supports(self, source_path: str) -> bool:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension and convert it to lowercase
        file_extension = file_path.suffix.lower()

        # Check whether the file is a supported image format
        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Use the OCR component to recognize text inside the image
        # The result is returned as a regular text string
        content = self._ocr_extractor.extract_text(source_path)

        # Open the image to read its basic properties
        # The with statement ensures that the image is closed after processing
        with Image.open(source_path) as image:
            # Store additional information about the image
            metadata = {
                "file_name": file_path.name,
                "image_format": image.format,
                "width": image.width,
                "height": image.height
            }

        # Create a common Document object containing the recognized text
        return Document(
            content=content,
            source_path=str(file_path),
            document_type=file_path.suffix.lower().lstrip("."),
            metadata=metadata
        )
