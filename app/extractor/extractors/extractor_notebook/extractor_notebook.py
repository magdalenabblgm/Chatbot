
import json
from pathlib import Path
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorNotebook(ExtractorBase):
    # Define the file extension supported by this extractor
    SUPPORTED_EXTENSIONS = {".ipynb"}

    def supports(self, source_path: str) -> bool:
        # Check whether the file is a supported Jupyter Notebook
        file_extension = Path(source_path).suffix.lower()

        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Open the notebook file and read its JSON content
        with open(source_path, "r", encoding="utf-8") as file:
            notebook = json.load(file)

        # Create a list to collect content from notebook cells
        content_parts = []

        # Get all notebook cells
        cells = notebook.get("cells", [])

        # Iterate through all cells and keep track of their positions
        for cell_number, cell in enumerate(cells, start=1):
            # Get the type and source content of the current cell
            cell_type = cell.get("cell_type", "")
            cell_source = cell.get("source", "")

            # Convert the source list into one string if necessary
            if isinstance(cell_source, list):
                cell_source = "".join(cell_source)

            # Skip cells that do not contain meaningful content
            if not cell_source.strip():
                continue

            # Add the cell number, type and content
            cell_content = f"Cell {cell_number} ({cell_type})\n{cell_source}"
            content_parts.append(cell_content)

        # Combine the content from all cells into one string
        content = "\n\n".join(content_parts)

        # Get notebook metadata if it exists
        notebook_metadata = notebook.get("metadata", {})

        # Get kernel information if it is available
        kernel_name = notebook_metadata.get("kernelspec", {}).get("name")

        # Store additional information about the notebook
        metadata = {
            "file_name": file_path.name,
            "cell_count": len(cells),
            "kernel_name": kernel_name
        }

        # Create a common Document object
        return Document(content=content, source_path=str(file_path), document_type="ipynb", metadata=metadata)
