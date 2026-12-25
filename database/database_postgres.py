
from collections.abc import AbstractContextManager

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session, sessionmaker

from database.database_base import DatabaseBase
from database.database_config import DatabaseConfig


class DatabasePostgres(DatabaseBase):

    def __init__(self, config: DatabaseConfig) -> None:
        database_url = URL.create(
            drivername="postgresql+psycopg",
            username=config.credentials.username,
            password=config.credentials.password.get_secret_value(),
            host=config.host,
            port=config.port,
            database=config.database_name
        )

        self._engine = create_engine(
            database_url,
            pool_pre_ping=True
        )

        self._session_factory = sessionmaker(
            bind=self._engine,
            expire_on_commit=False
        )

    def transaction(self) -> AbstractContextManager[Session]:
        return self._session_factory.begin()

    def close(self) -> None:
        self._engine.dispose()
