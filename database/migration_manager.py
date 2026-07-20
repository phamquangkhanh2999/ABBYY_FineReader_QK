import os
from database.engine import DatabaseEngine
from utils.logger import logger

class MigrationManager:
    def __init__(self):
        self.engine = DatabaseEngine()
        self.migrations_dir = os.path.join(os.path.dirname(__file__), "migrations")
        
    def init_migration_table(self):
        self.engine.execute_query("""
            CREATE TABLE IF NOT EXISTS migrations (
                version INTEGER PRIMARY KEY,
                applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
    def get_current_version(self) -> int:
        result = self.engine.execute_query("SELECT MAX(version) FROM migrations")
        if result and result[0][0] is not None:
            return int(result[0][0])
        return 0
        
    def run_migrations(self):
        self.init_migration_table()
        current_version = self.get_current_version()
        logger.info(f"MigrationManager: Current DB version is {current_version}")
        
        # Lấy danh sách các file SQL
        if not os.path.exists(self.migrations_dir):
            os.makedirs(self.migrations_dir)
            
        files = [f for f in os.listdir(self.migrations_dir) if f.endswith(".sql")]
        files.sort()
        
        for file in files:
            # v001_initial.sql -> 1
            try:
                version_str = file.split("_")[0][1:]
                file_version = int(version_str)
                
                if file_version > current_version:
                    logger.info(f"Applying migration: {file}")
                    with open(os.path.join(self.migrations_dir, file), 'r', encoding='utf-8') as f:
                        sql = f.read()
                        
                    with self.engine.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.executescript(sql)
                        cursor.execute("INSERT INTO migrations (version) VALUES (?)", (file_version,))
                        conn.commit()
                    logger.info(f"Migration {file} applied successfully.")
            except Exception as e:
                logger.error(f"MigrationManager: Error applying {file}: {e}")
