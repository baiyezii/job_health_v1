import sqlite3
from config.settings import settings
from datetime import datetime
import os

os.makedirs(os.path.dirname(settings.DB_PATH), exist_ok=True)

class AgentMemory:
    def __init__(self):
        self.conn = sqlite3.connect(settings.DB_PATH, check_same_thread=False)
        self.init_table()

    def init_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS agent_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            input TEXT,
            report TEXT,
            create_time TEXT
        )
        """)
        self.conn.commit()

    def save_history(self, user_id: str, input_text: str, report: str):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO agent_history VALUES (NULL, ?, ?, ?, ?)",
            (user_id, input_text, report, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        self.conn.commit()

    def get_user_history(self, user_id: str, limit:int=7):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM agent_history WHERE user_id=? ORDER BY id DESC LIMIT ?",
            (user_id, limit)
        )
        return cursor.fetchall()

memory = AgentMemory()