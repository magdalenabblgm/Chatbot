from abc import ABC, abstractmethod


class DatabaseBase(ABC):
    @abstractmethod
    def execute(self, query: str, parameters: tuple = None) -> int:
        # Execute an SQL command that modifies the database
        pass

    @abstractmethod
    def fetch_one(self, query: str, parameters: tuple = None) -> dict:
        # Retrieve a single row from the database
        pass

    @abstractmethod
    def fetch_all(self, query: str, parameters: tuple = None) -> list[dict]:
        # Retrieve multiple rows from the database
        pass

    @abstractmethod
    def execute_many(self, query: str, parameters_list: list[tuple]) -> None:
        # Execute the same SQL command with multiple parameter sets
        pass

    @abstractmethod
    def close(self) -> None:
        # Close the database connection
        pass