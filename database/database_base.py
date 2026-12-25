
from abc import ABC, abstractmethod
from collections.abc import Iterator
from sqlalchemy.orm import Session


class DatabaseBase(ABC):

    @abstractmethod
    def transaction(self) -> Iterator[Session]:
        raise NotImplementedError("Must be implemented")

    @abstractmethod
    def close(self) -> None:
        raise NotImplementedError("Must be implemented")
