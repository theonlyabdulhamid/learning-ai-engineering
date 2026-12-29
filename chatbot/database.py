
import sqlite3
from pathlib import Path
from contextlib import closing


# Get the directory containing this Python file
BASE_DIR = Path(__file__).resolve().parent

# Define the database location
DB_PATH = BASE_DIR / "chatbot.db"


def create_connection():
    connection = sqlite3.connect(
        DB_PATH,
        timeout=10
    )

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_table():
    with closing(create_connection()) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL
                )
            """)


def save_message(role, content):
    with closing(create_connection()) as connection:
        with connection:
            connection.execute(
                """
                INSERT INTO messages (role, content)
                VALUES (?, ?)
                """,
                (role, content)
            )


def get_history():
    with closing(create_connection()) as connection:
        with connection:
            cursor = connection.execute(
                """
                SELECT role, content
                FROM messages
                ORDER BY id ASC
                """
            )

            return cursor.fetchall()


def check_database():
    with closing(create_connection()) as connection:
        result = connection.execute(
            "PRAGMA integrity_check"
        ).fetchone()

        return result[0]
