
from pathlib import Path
from docx import Document as WordDocument
from openpyxl import load_workbook
from pptx import Presentation
from app.data_models.document import Document
from app.extractor.extractors.extractor_base import ExtractorBase


class ExtractorOffice(ExtractorBase):
    # Define all Office file extensions supported by this extractor
    SUPPORTED_EXTENSIONS = {".docx", ".xlsx", ".pptx"}

    def supports(self, source_path: str) -> bool:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension and convert it to lowercase
        file_extension = file_path.suffix.lower()

        # Check whether the file belongs to a supported Office format
        return file_extension in self.SUPPORTED_EXTENSIONS

    def extract(self, source_path: str) -> Document:
        # Convert the source path into a Path object
        file_path = Path(source_path)

        # Get the file extension to determine the extraction method
        file_extension = file_path.suffix.lower()

        # Select the appropriate extraction method based on the file format
        if file_extension == ".docx":
            # Extract paragraphs and tables from a Word document
            content, metadata = self._extract_word(source_path)

        elif file_extension == ".xlsx":
            # Extract worksheet data from an Excel workbook
            content, metadata = self._extract_excel(source_path)

        else:
            # Extract text from slides in a PowerPoint presentation
            content, metadata = self._extract_powerpoint(source_path)

        # Create a common Document object from the extracted content
        # The rest of the application does not need to know the original Office format
        return Document(
            content=content,
            source_path=str(file_path),
            document_type=file_extension.lstrip("."),
            metadata=metadata
        )

    def _extract_word(self, source_path: str) -> tuple:
        # Open the Word document using python-docx
        word_document = WordDocument(source_path)

        # Create a list to collect text from paragraphs and tables
        content_parts = []

        # Iterate through all paragraphs in the document
        for paragraph in word_document.paragraphs:
            # Ignore paragraphs that contain only whitespace
            if paragraph.text.strip():
                # Add the paragraph text to the extracted content
                content_parts.append(paragraph.text)

        # Iterate through all tables in the document
        for table in word_document.tables:
            # Process every row in the current table
            for row in table.rows:
                # Extract the text from every cell in the row
                # Separate cell values to preserve the table structure
                row_content = " | ".join(
                    cell.text for cell in row.cells
                )

                # Add the converted row to the extracted content
                content_parts.append(row_content)

        # Combine all paragraphs and table rows into one string
        content = "\n".join(content_parts)

        # Store additional information about the Word document
        metadata = {
            "file_name": Path(source_path).name,
            "paragraph_count": len(word_document.paragraphs),
            "table_count": len(word_document.tables)
        }

        # Return the extracted text and its metadata
        return content, metadata

    def _extract_excel(self, source_path: str) -> tuple:
        # Open the Excel workbook in read-only mode
        # This reduces memory usage when processing large workbooks
        # data_only=True reads the values stored for formula cells when available
        workbook = load_workbook(
            source_path,
            read_only=True,
            data_only=True
        )

        # Create a list to collect content from all worksheets
        content_parts = []

        # Iterate through every worksheet in the workbook
        for worksheet in workbook.worksheets:
            # Add the worksheet name to identify where the data comes from
            content_parts.append(f"Sheet: {worksheet.title}")

            # Read worksheet rows as tuples of cell values
            # values_only=True returns values instead of cell objects
            for row in worksheet.iter_rows(values_only=True):
                # Convert every cell value into a string
                # Replace empty cells with an empty string
                row_content = " | ".join(
                    str(value) if value is not None else ""
                    for value in row
                )

                # Ignore rows that do not contain any meaningful values
                if row_content.strip(" |"):
                    # Add the converted row to the extracted content
                    content_parts.append(row_content)

        # Combine all worksheet names and rows into one string
        content = "\n".join(content_parts)

        # Store additional information about the Excel workbook
        metadata = {
            "file_name": Path(source_path).name,
            "sheet_count": len(workbook.worksheets),
            "sheet_names": workbook.sheetnames
        }

        # Close the workbook after all worksheet data has been extracted
        workbook.close()

        # Return the extracted text and its metadata
        return content, metadata

    def _extract_powerpoint(self, source_path: str) -> tuple:
        # Open the PowerPoint presentation
        presentation = Presentation(source_path)

        # Create a list to collect text from all slides
        content_parts = []

        # Iterate through all slides and keep track of their numbers
        for slide_number, slide in enumerate(
            presentation.slides,
            start=1
        ):
            # Add the slide number to preserve the presentation structure
            content_parts.append(f"Slide {slide_number}")

            # Iterate through all objects on the current slide
            for shape in slide.shapes:
                # Check whether the current object contains a text frame
                if shape.has_text_frame and shape.text.strip():
                    # Extract the text from the current object
                    content_parts.append(shape.text)

                # Check whether the current object contains a table
                if shape.has_table:
                    # Iterate through all rows in the table
                    for row in shape.table.rows:
                        # Extract text from every cell in the current row
                        row_content = " | ".join(
                            cell.text for cell in row.cells
                        )

                        # Add the converted table row to the extracted content
                        content_parts.append(row_content)

        # Combine text from all slides into one string
        content = "\n".join(content_parts)

        # Store additional information about the presentation
        metadata = {
            "file_name": Path(source_path).name,
            "slide_count": len(presentation.slides)
        }

        # Return the extracted text and its metadata
        return content, metadata
