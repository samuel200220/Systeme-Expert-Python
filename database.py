import sqlite3
import os
from datetime import datetime

class Database:
    def __init__(self, db_path="maintenance_history.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS diagnostics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    user_answers TEXT,
                    diagnosis TEXT,
                    confidence REAL,
                    problem_type TEXT
                )
            ''')
            conn.commit()

    def save_diagnostic(self, answers, diagnosis, confidence, problem_type):
        """
        Saves a diagnostic session to the database.
        :param answers: Dict of user responses
        :param diagnosis: The deduced solution
        :param confidence: Confidence score
        :param problem_type: Category of the problem
        """
        import json
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO diagnostics (timestamp, user_answers, diagnosis, confidence, problem_type)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                json.dumps(answers),
                diagnosis,
                confidence,
                problem_type
            ))
            conn.commit()

    def get_history(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM diagnostics ORDER BY timestamp DESC')
            return cursor.fetchall()
