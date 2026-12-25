
from abc import ABC, abstractmethod
from collections.abc import AbstractContextManager

from sqlalchemy.orm import Session


class DatabaseBase(ABC):

    @abstractmethod
    def transaction(self) -> AbstractContextManager[Session]:
        raise NotImplementedError

    @abstractmethod
    def close(self) -> None:
        raise NotImplementedError
