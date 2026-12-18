
import json
from pathlib import Path
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorNotebook(ExtractorBase):
    # Define the file extension supported by this extractor
    SUPPORTED_EXTENSIONS = {".ipynb"}

    def supports(self, source_path: str) -> bool:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension and convert it to lowercase
        file_extension = file_path.suffix.lower()

        # Check whether the file is a supported Jupyter Notebook
        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Open the notebook file and read its JSON content
        with open(source_path, "r", encoding="utf-8") as file:
            # Convert the JSON data into a Python dictionary
            notebook = json.load(file)

        # Create a list to collect content from notebook cells
        content_parts = []

        # Get all notebook cells
        # Use an empty list if the notebook does not contain a cells field
        cells = notebook.get("cells", [])

        # Iterate through all cells and keep track of their positions
        for cell_number, cell in enumerate(cells, start=1):
            # Get the type of the current cell
            # Common types are markdown, code and raw
            cell_type = cell.get("cell_type", "")

            # Get the source content of the current cell
            cell_source = cell.get("source", "")

            # Notebook cell source can be stored as a list of strings
            # Convert the list into one string if necessary
            if isinstance(cell_source, list):
                cell_source = "".join(cell_source)

            # Skip cells that do not contain meaningful content
            if not cell_source.strip():
                continue

            # Add the cell number and type to preserve notebook structure
            # This helps distinguish explanations from code examples
            content_parts.append(
                f"Cell {cell_number} ({cell_type})\n{cell_source}"
            )

        # Combine the content from all cells into one string
        # Separate cells with an empty line for better readability
        content = "\n\n".join(content_parts)

        # Get notebook metadata if it exists
        notebook_metadata = notebook.get("metadata", {})

        # Get kernel information if it is available
        kernel_name = notebook_metadata.get(
            "kernelspec", {}
        ).get("name")

        # Store additional information about the notebook
        metadata = {
            "file_name": file_path.name,
            "cell_count": len(cells),
            "kernel_name": kernel_name
        }

        # Create a common Document object containing the extracted content
        return Document(
            content=content,
            source_path=str(file_path),
            document_type="ipynb",
            metadata=metadata
        )
