from abc import ABC, abstractmethod


class DataModelBase(ABC):
    def __init__(self, content: str, metadata: dict = None):
        # Store the content of the data model
        self.content = content

        # Store additional information about the data model
        self.metadata = metadata if metadata is not None else {}

    @property
    @abstractmethod
    def id(self) -> str:
        # Return the unique identifier of the data model
        pass