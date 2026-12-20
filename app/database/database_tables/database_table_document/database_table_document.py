from app.database.database_tables.database_table_base import DatabaseTableBase


class DatabaseTableDocument(DatabaseTableBase):
    def save(self, document) -> None:
        # Save the document in the documents table
        pass

    def get_by_id(self, document_id: str):
        # Retrieve a document by its identifier
        pass

    def delete(self, document_id: str) -> bool:
        # Delete a document by its identifier
        pass

    def get_all(self):
        # Retrieve all documents from the documents table
        pass