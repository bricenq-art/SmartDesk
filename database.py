
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "smartdesk.db"


def get_connection():
    """Create a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Initialize the support tickets table."""
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                solution TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Open',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()
    finally:
        connection.close()


def create_ticket(description, category, priority, solution):
    """Create a new support ticket and return its ID."""
    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO tickets
            (description, category, priority, solution)
            VALUES (?, ?, ?, ?)
        """, (description, category, priority, solution))

        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def get_tickets():
    """Retrieve all support tickets."""
    connection = get_connection()

    try:
        return connection.execute("""
            SELECT * FROM tickets
            ORDER BY id DESC
        """).fetchall()
    finally:
        connection.close()


def update_ticket_status(ticket_id, status):
    """Update the status of an existing ticket."""
    valid_statuses = ("Open", "In Progress", "Resolved")

    if status not in valid_statuses:
        raise ValueError("Invalid ticket status.")

    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE tickets
            SET status = ?
            WHERE id = ?
        """, (status, ticket_id))

        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
    print("SmartDesk database initialized successfully.")
