import sqlite3
import os
from config.settings import settings
from utils.logger import logger

class DatabaseEngine:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_db()
        return cls._instance
        
    def _init_db(self):
        workspace = settings.get("workspace_path")
        if not os.path.exists(workspace):
            os.makedirs(workspace)
        self.db_path = os.path.join(workspace, "ocr_pdf_pro.db")
        
    def get_connection(self):
        return sqlite3.connect(self.db_path)
        
    def execute_query(self, query: str, params: tuple = ()):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                conn.commit()
                return cursor.fetchall()
        except sqlite3.Error as e:
            logger.error(f"Database Error: {e}")
            return []
