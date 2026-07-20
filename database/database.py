import sqlite3
import os
from utils.logger import logger

class DatabaseManager:
    def __init__(self, db_path="ocr_history.db"):
        self.db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database", db_path)
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS ocr_history (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        filename TEXT NOT NULL,
                        filepath TEXT NOT NULL,
                        language TEXT,
                        date DATETIME DEFAULT CURRENT_TIMESTAMP,
                        page_count INTEGER DEFAULT 1,
                        average_confidence REAL,
                        result_file TEXT
                    )
                ''')
                
                # Phase 6: Sessions and Workflows
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS sessions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        session_id TEXT UNIQUE NOT NULL,
                        name TEXT,
                        created DATETIME DEFAULT CURRENT_TIMESTAMP,
                        updated DATETIME DEFAULT CURRENT_TIMESTAMP,
                        status TEXT,
                        workspace TEXT
                    )
                ''')
                
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS workflow_history (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        session_id TEXT NOT NULL,
                        workflow_name TEXT NOT NULL,
                        start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
                        end_time DATETIME,
                        status TEXT
                    )
                ''')
                
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS recent_documents (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        filepath TEXT NOT NULL,
                        last_opened DATETIME DEFAULT CURRENT_TIMESTAMP,
                        session_id TEXT
                    )
                ''')
                
                conn.commit()
                logger.info("Database initialized successfully.")
        except Exception as e:
            logger.error(f"Database init error: {e}")

    def insert_history(self, filename, filepath, language, page_count, avg_conf, result_file):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO ocr_history (filename, filepath, language, page_count, average_confidence, result_file)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (filename, filepath, language, page_count, avg_conf, result_file))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            logger.error(f"Error inserting history: {e}")
            return -1
