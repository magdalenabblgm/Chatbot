from pathlib import Path
import psycopg
from psycopg.rows import dict_row
from pgvector.psycopg import register_vector
from app.database.database_base import DatabaseBase


class DatabasePostgres(DatabaseBase):
    def __init__(self, host: str, database: str, user: str, password: str, port: int = 5432):
        # Establish a connection to the PostgreSQL database
        self._connection = psycopg.connect(host=host, dbname=database, user=user, password=password, port=port, row_factory=dict_row, autocommit=True)

        # Register the pgvector type for embedding operations
        register_vector(self._connection)

    def execute(self, query: str, parameters: tuple = None) -> int:
        # Create a cursor for executing the SQL command
        cursor = self._connection.cursor()

        try:
            # Execute the SQL command
            cursor.execute(query, parameters)

            # Return the number of affected rows
            return cursor.rowcount

        finally:
            # Close the cursor after the operation
            cursor.close()

    def fetch_one(self, query: str, parameters: tuple = None) -> dict:
        # Create a cursor for retrieving a database row
        cursor = self._connection.cursor()

        try:
            # Execute the SQL query
            cursor.execute(query, parameters)

            # Return the first matching row
            return cursor.fetchone()

        finally:
            # Close the cursor after retrieving the result
            cursor.close()

    def fetch_all(self, query: str, parameters: tuple = None) -> list[dict]:
        # Create a cursor for retrieving database rows
        cursor = self._connection.cursor()

        try:
            # Execute the SQL query
            cursor.execute(query, parameters)

            # Return all matching rows
            return cursor.fetchall()

        finally:
            # Close the cursor after retrieving the results
            cursor.close()

    def execute_many(self, query: str, parameters_list: list[tuple]) -> None:
        # Create a cursor for executing multiple SQL commands
        cursor = self._connection.cursor()

        try:
            # Execute the SQL command for every parameter set
            cursor.executemany(query, parameters_list)

        finally:
            # Close the cursor after the operation
            cursor.close()

    def create_tables(self) -> None:
        # Locate the SQL file containing the database schema
        sql_file_path = Path(__file__).parent.parent / "database_create" / "database_create_table.sql"

        # Read the SQL commands from the schema file
        sql_commands = sql_file_path.read_text(encoding="utf-8")

        # Create a cursor for executing the schema commands
        cursor = self._connection.cursor()

        try:
            # Execute all SQL commands from the schema file
            cursor.execute(sql_commands, prepare=False)

        finally:
            # Close the cursor after schema creation
            cursor.close()

    def close(self) -> None:
        # Close the PostgreSQL connection
        self._connection.close()