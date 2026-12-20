from abc import ABC, abstractmethod
from app.database.database_base import DatabaseBase


class DatabaseTableBase(ABC):
    def __init__(self, database: DatabaseBase):
        # Store the database dependency used by the table
        self._database = database

    @abstractmethod
    def save(self, data) -> None:
        # Save a data model in the database table
        pass

    @abstractmethod
    def get_by_id(self, data_id: str):
        # Retrieve a data model by its identifier
        pass

    @abstractmethod
    def delete(self, data_id: str) -> bool:
        # Delete a data model by its identifier
        pass