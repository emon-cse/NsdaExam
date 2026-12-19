
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATABASE = BASE_DIR / "sunrise_library.db"
SCHEMA = BASE_DIR / "schema.sql"


def create_database():

    # Connect to SQLite database
    conn = sqlite3.connect(DATABASE)

    try:
        conn.execute("PRAGMA foreign_keys = ON")
        with open(SCHEMA, "r", encoding="utf-8") as file:
            sql_script = file.read()

        conn.executescript(sql_script)

        print("Database and tables created successfully!")

    finally:
        conn.close()


if __name__ == "__main__":
    create_database()
