
import csv
from pathlib import Path
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorTable(ExtractorBase):
    # Define all table file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".csv", ".tsv"}

    def supports(self, source_path: str) -> bool:
        # Check whether the file is a supported table format
        file_extension = Path(source_path).suffix.lower()

        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Determine the delimiter based on the file format
        file_extension = file_path.suffix.lower()

        if file_extension == ".csv":
            delimiter = ","
        else:
            delimiter = "\t"

        # Create a list to store extracted table rows
        rows = []

        # Open the file and read its content
        with open(source_path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file, delimiter=delimiter)

            # Read the table row by row
            for row in reader:
                rows.append(row)

        # Convert the extracted rows into text
        content_parts = []

        for row in rows:
            row_content = " | ".join(row)
            content_parts.append(row_content)

        content = "\n".join(content_parts)

        # Calculate the maximum number of columns
        column_count = 0

        for row in rows:
            if len(row) > column_count:
                column_count = len(row)

        # Store additional information about the extracted table
        metadata = {
            "file_name": file_path.name,
            "row_count": len(rows),
            "column_count": column_count
        }

        # Create a common Document object
        return Document(content=content, source_path=str(file_path), document_type=file_extension.lstrip("."), metadata=metadata)
