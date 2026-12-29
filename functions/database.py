"""
Cyber Central
database.py
This file contains all the functions that relate to the database

Authors:
    - Isaac Allen (email)
    - Zack Orton (email)
    - Benji Walsh (benjicwlash@gmail.com)

11/25/26
"""

#imports
import sqlite3
from pathlib import Path

DB_PATH =Path(__file__).parent.parent / "cyber_central.db"

def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def create_tables():
    con = connect()
    con.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()


if __name__ == "__main__":
    create_tables()
    print("Tables created!")