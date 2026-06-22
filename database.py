import sqlite3

DB_NAME = "books.db"

def get_db():
    conn = sqlite3.connect(DB_NAME) # opens a brand new connection to the database
    conn.row_factory = sqlite3.Row #  this makes query results behave like dictionaries
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()