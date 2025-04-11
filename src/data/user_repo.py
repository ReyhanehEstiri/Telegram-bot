import sqlite3
from typing import Optional
from telegram import User, Bot
from datetime import datetime


class UserRepository:
    def __init__(self, db_path: str = "users.db"):
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    first_name TEXT NOT NULL,
                    last_name TEXT,
                    username TEXT,
                    language_code TEXT,
                    step TEXT,
                    join_datetime TEXT
                )
            """)

    def add_or_update_user(self, user: User, bot: Bot):
        with self.conn:
            self.conn.execute("""
                INSERT INTO users (id, first_name, last_name, username, language_code, step, join_datetime)
                VALUES (?, ?, ?, ?, ?, NULL, ?)
                ON CONFLICT(id) DO UPDATE SET
                    first_name=excluded.first_name,
                    last_name=excluded.last_name,
                    username=excluded.username,
                    language_code=excluded.language_code
            """, (
                user.id,
                user.first_name,
                user.last_name,
                user.username,
                user.language_code,
                datetime.utcnow().isoformat()
            ))

    def get_user(self, user_id: int) -> Optional[dict]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        if row:
            return {
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "username": row[3],
                "language_code": row[4],
                "step": row[5],
                "join_datetime": row[6]
            }
        return None

    def get_all_users(self) -> list[dict]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        return [
            {
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "username": row[3],
                "language_code": row[4],
                "step": row[5],
                "join_datetime": row[6]
            }
            for row in rows
        ]
    
    def set_user_step(self, user_id: int, step: str) -> None:
        with self.conn:
            self.conn.execute(
                "UPDATE users SET step = ? WHERE id = ?",
                (step, user_id)
            )


    def get_user_step(self, user_id: int) -> Optional[str]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT step FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        return row[0] if row else None
