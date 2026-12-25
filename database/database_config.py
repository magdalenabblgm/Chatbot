
import os
from dataclasses import dataclass
from dotenv import load_dotenv
from database.database_credentials import DatabaseCredentials


@dataclass(frozen=True)
class DatabaseConfig:
    host: str
    port: int
    database_name: str
    credentials: DatabaseCredentials

    @classmethod
    def from_environment(cls) -> "DatabaseConfig":
        load_dotenv()

        credentials = DatabaseCredentials(
            username=os.getenv("POSTGRES_USER", ""),
            password=os.getenv("POSTGRES_PASSWORD", "")
        )

        return cls(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            database_name=os.getenv("POSTGRES_DB", ""),
            credentials=credentials
        )
