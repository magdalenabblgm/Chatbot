
from PIL import Image
import pytesseract


class ExtractorOCR:
    def __init__(self, language: str = "eng"):
        # Store the language used by Tesseract for text recognition
        # The default language is English
        self._language = language

    def extract_text(self, source_path: str) -> str:
        # Open the image from the provided file path
        image = Image.open(source_path)

        # Use Tesseract OCR to recognize text inside the image
        # The selected language determines which characters can be recognized
        extracted_text = pytesseract.image_to_string(
            image,
            lang=self._language
        )

        # Return the recognized text as a string
        return extracted_text
