import sqlite3
from pathlib import Path


# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file location
DATABASE_NAME = BASE_DIR / "hotel.db"


def get_connection():

    connection = sqlite3.connect(DATABASE_NAME)

    # Return database records as dictionary-like objects
    connection.row_factory = sqlite3.Row

    # Enable foreign key enforcement
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS rooms (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                room_number TEXT NOT NULL UNIQUE,

                room_type TEXT NOT NULL,

                price REAL NOT NULL CHECK(price >= 0),

                status TEXT NOT NULL DEFAULT 'available'

                CHECK(status IN (
                    'available',
                    'occupied',
                    'reserved',
                    'maintenance',
                    'cleaning'
                ))

            )
        """)


def get_room_statistics():

    with get_connection() as connection:

        result = connection.execute("""
            SELECT

                COUNT(*) AS total_rooms,

                SUM(
                    CASE WHEN status = 'available'
                    THEN 1 ELSE 0 END
                ) AS available_rooms,

                SUM(
                    CASE WHEN status = 'occupied'
                    THEN 1 ELSE 0 END
                ) AS occupied_rooms,

                SUM(
                    CASE WHEN status = 'reserved'
                    THEN 1 ELSE 0 END
                ) AS reserved_rooms,

                SUM(
                    CASE WHEN status = 'maintenance'
                    THEN 1 ELSE 0 END
                ) AS maintenance_rooms,

                SUM(
                    CASE WHEN status = 'cleaning'
                    THEN 1 ELSE 0 END
                ) AS cleaning_rooms

            FROM rooms
        """)

        return dict(result.fetchone())