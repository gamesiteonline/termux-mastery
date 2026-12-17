#!/usr/bin/env python3
"""Simple SQLite database demonstration for Termux."""

import sqlite3
import sys
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")

def init_db():
    """Create the database and a sample table if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS records ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, "
        "value REAL)"
    )
    # Insert a demo row
    cursor.execute(
        "INSERT OR IGNORE INTO records (name, value) VALUES (?, ?)",
        ("example", 42.0)
    )
    conn.commit()
    conn.close()
    print("Database initialized with a sample record.")


def query_records():
    """Read and display all records."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, value FROM records")
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print("ID | Name | Value")
        print("---|------|------")
        for row in rows:
            print(f"{row[0]:2} | {row[1]:4} | {row[2]:5}")
    else:
        print("No records found.")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "init":
        init_db()
    elif len(sys.argv) > 1 and sys.argv[1] == "show":
        query_records()
    else:
        print("Usage: python app.py [init|show]")


if __name__ == "__main__":
    main()
