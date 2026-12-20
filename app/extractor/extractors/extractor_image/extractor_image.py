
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
        self._ocr_extractor = ocr_extractor

    def supports(self, source_path: str) -> bool:
        # Check whether the file is a supported image format
        file_extension = Path(source_path).suffix.lower()

        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Recognize text inside the image using the OCR component
        content = self._ocr_extractor.extract_text(source_path)

        # Open the image to read its basic properties
        with Image.open(source_path) as image:
            metadata = {
                "file_name": file_path.name,
                "image_format": image.format,
                "width": image.width,
                "height": image.height
            }

        # Create a common Document object containing the recognized text
        return Document(content=content, source_path=str(file_path), document_type=file_path.suffix.lower().lstrip("."), metadata=metadata)
