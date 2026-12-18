from abc import ABC, abstractmethod
from app.data_models.document import Document


class ExtractorBase(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def extract(self, source_path: str) -> Document:
        # Extract and normalize the content from the source file
        # Return the extracted content as a common Document object
        pass

    @abstractmethod
    def supports(self, source_path: str) -> bool:
        # Check whether this extractor supports the given file
        pass
