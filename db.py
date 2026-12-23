
import sqlite3
from datetime import datetime
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "recoverease.db"


def create_database():

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS recovery_responses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            issue TEXT NOT NULL,

            answer_one TEXT,

            answer_two TEXT,

            language TEXT NOT NULL,

            submitted_at TEXT NOT NULL

        )
    """)

    connection.commit()

    connection.close()


def save_response(issue, answers, language):

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    submitted_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    answer_one = answers[0] if len(answers) > 0 else "unsure"

    answer_two = answers[1] if len(answers) > 1 else "unsure"

    cursor.execute("""
        INSERT INTO recovery_responses
        (
            issue,
            answer_one,
            answer_two,
            language,
            submitted_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        issue,
        answer_one,
        answer_two,
        language,
        submitted_at
    ))

    connection.commit()

    connection.close()


def get_all_responses():

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM recovery_responses
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records
