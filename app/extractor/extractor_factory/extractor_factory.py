
from app.extractor.extractors.extractor_base import ExtractorBase
from app.extractor.extractors.extractor_image import ExtractorImage
from app.extractor.extractors.extractor_notebook import ExtractorNotebook
from app.extractor.extractors.extractor_office import ExtractorOffice
from app.extractor.extractors.extractor_table import ExtractorTable
from app.extractor.extractors.extractor_text import ExtractorText
from app.extractor.ocr.extractor_ocr import ExtractorOCR


class ExtractorFactory:
    def __init__(self):
        # Create the OCR component required by the image extractor
        self._ocr_extractor = ExtractorOCR()

        # Create all supported extractors
        self._extractors = [
            ExtractorText(),
            ExtractorTable(),
            ExtractorOffice(),
            ExtractorImage(self._ocr_extractor),
            ExtractorNotebook()
        ]

    def create(self, source_path: str) -> ExtractorBase:
        # Find the extractor that supports the given file
        for extractor in self._extractors:
            if extractor.supports(source_path):
                return extractor

        # Raise an error if no extractor supports the file format
        raise ValueError(f"No extractor supports the file: {source_path}")
