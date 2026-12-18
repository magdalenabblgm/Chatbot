
import csv
from pathlib import Path
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorTable(ExtractorBase):
    # Define all table file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".csv", ".tsv"}

    def supports(self, source_path: str) -> bool:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension and convert it to lowercase
        file_extension = file_path.suffix.lower()

        # Check whether the file is a supported table format
        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Determine the file format from its extension
        file_extension = file_path.suffix.lower()

        # CSV files use commas, while TSV files use tab characters
        # Select the correct delimiter based on the file format
        delimiter = "," if file_extension == ".csv" else "\t"

        # Create a list to store all extracted table rows
        rows = []

        # Open the file in read mode
        # Use utf-8-sig to handle files that contain a UTF-8 BOM
        # Use newline="" to let the csv module handle line endings correctly
        with open(source_path, "r", encoding="utf-8-sig", newline="") as file:
            # Create a CSV reader that separates values using the selected delimiter
            reader = csv.reader(file, delimiter=delimiter)

            # Read the table row by row
            for row in reader:
                # Store the current row as a list of cell values
                rows.append(row)

        # Convert the extracted rows into a text representation
        # Separate individual cells using a vertical bar
        # This makes the table easier to understand after text extraction
        content = "\n".join(
            " | ".join(row) for row in rows
        )

        # Store additional information about the extracted table
        metadata = {
            "file_name": file_path.name,
            "row_count": len(rows),
            "column_count": max((len(row) for row in rows), default=0)
        }

        # Create a common Document object containing the table content
        return Document(
            content=content,
            source_path=str(file_path),
            document_type=file_extension.lstrip("."),
            metadata=metadata
        )
