from app.data_models.document import Document
from app.extractor.extractor_factory import ExtractorFactory


class ExtractorCoordinator:
    def __init__(self, extractor_factory: ExtractorFactory = None):
        # Store the factory responsible for selecting the appropriate extractor
        self._extractor_factory = extractor_factory or ExtractorFactory()

    def extract(self, source_path: str) -> Document:
        # Select the extractor that supports the given file
        extractor = self._extractor_factory.create(source_path)

        # Extract and normalize the file content
        document = extractor.extract(source_path)

        # Return the extracted content as a common Document object
        return document