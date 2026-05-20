"""
Database setup and connection handler
"""

import sqlite3
import os

DB_PATH = "hospital.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_db():
    """Create all tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS patients (
            patient_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name         TEXT    NOT NULL,
            age          INTEGER NOT NULL,
            gender       TEXT    NOT NULL CHECK(gender IN ('Male','Female','Other')),
            phone        TEXT    NOT NULL UNIQUE,
            address      TEXT,
            blood_group  TEXT,
            created_at   TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS doctors (
            doctor_id    INTEGER PRIMARY KEY AUTOINCREMENT,
            name         TEXT    NOT NULL,
            specialization TEXT  NOT NULL,
            phone        TEXT    NOT NULL UNIQUE,
            email        TEXT,
            available    INTEGER DEFAULT 1,
            created_at   TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id     INTEGER NOT NULL REFERENCES patients(patient_id) ON DELETE CASCADE,
            doctor_id      INTEGER NOT NULL REFERENCES doctors(doctor_id)  ON DELETE CASCADE,
            appointment_date TEXT  NOT NULL,
            appointment_time TEXT  NOT NULL,
            reason         TEXT,
            status         TEXT    DEFAULT 'Scheduled'
                           CHECK(status IN ('Scheduled','Completed','Cancelled')),
            created_at     TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS medical_records (
            record_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id     INTEGER NOT NULL REFERENCES patients(patient_id) ON DELETE CASCADE,
            doctor_id      INTEGER NOT NULL REFERENCES doctors(doctor_id),
            diagnosis      TEXT    NOT NULL,
            prescription   TEXT,
            notes          TEXT,
            record_date    TEXT    DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS billing (
            bill_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id     INTEGER NOT NULL REFERENCES patients(patient_id) ON DELETE CASCADE,
            appointment_id INTEGER REFERENCES appointments(appointment_id),
            amount         REAL    NOT NULL,
            paid           INTEGER DEFAULT 0,
            bill_date      TEXT    DEFAULT (datetime('now'))
        );
    """)

    conn.commit()
    conn.close()
    print("\n[✓] Database initialised successfully.")
