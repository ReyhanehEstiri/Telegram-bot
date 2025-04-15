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
    
    def get_total_users_count(self) -> int:
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM users")
        return cursor.fetchone()[0]
    
    def get_new_users_count(self, days: int = 7) -> int:
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM users 
            WHERE date(join_datetime) >= date('now', ?)
        """, (f"-{days} days",))
        return cursor.fetchone()[0]
    
    def get_active_users_count(self, days: int = 7) -> int:
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(DISTINCT id) FROM users
            WHERE date(join_datetime) >= date('now', ?)
            OR step IS NOT NULL
        """, (f"-{days} days",))
        return cursor.fetchone()[0]
    
    def get_users_by_language(self) -> dict:
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT language_code, COUNT(*) as count 
            FROM users 
            GROUP BY language_code
            ORDER BY count DESC
        """)
        return {row[0]: row[1] for row in cursor.fetchall()}
    
    def get_users_growth_data(self, days: int = 30) -> list:
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT date(join_datetime) as day, COUNT(*) as count
            FROM users
            WHERE date(join_datetime) >= date('now', ?)
            GROUP BY day
            ORDER BY day
        """, (f"-{days} days",))
        return cursor.fetchall()
    
    def get_recent_users(self, limit: int = 5) -> list[dict]:
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM users 
            ORDER BY datetime(join_datetime) DESC 
            LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        return [
            {
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "username": row[3],
                "language_code": row[4],
                "join_datetime": row[6]
            }
            for row in rows
        ]

    def get_user_by_username(self, username: str) -> Optional[dict]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE LOWER(username) = LOWER(?)", (username,))
        row = cursor.fetchone()
        if row:
            return {
                "id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "username": row[3],
                "language_code": row[4],
                "join_datetime": row[6]
            }
        return None
    
    def ban_user(self, user_id: int) -> None:
        with self.conn:
            self.conn.execute("""
                INSERT OR REPLACE INTO banned_users (user_id) 
                VALUES (?)
            """, (user_id,))

    def unban_user(self, user_id: int) -> None:
        with self.conn:
            self.conn.execute("""
                DELETE FROM banned_users 
                WHERE user_id = ?
            """, (user_id,))

    def is_banned(self, user_id: int) -> bool:
        cursor = self.conn.cursor()
        cursor.execute("SELECT 1 FROM banned_users WHERE user_id = ?", (user_id,))
        return cursor.fetchone() is not None

    def search_users(self, query: str) -> list[dict]:
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM users 
            WHERE id LIKE ? OR 
                first_name LIKE ? OR 
                last_name LIKE ? OR 
                username LIKE ?
            LIMIT 50
        """, (f"%{query}%", f"%{query}%", f"%{query}%", f"%{query}%"))
        return [dict(row) for row in cursor.fetchall()]

    def log_activity(self, user_id: int, action: str) -> None:
        with self.conn:
            self.conn.execute("""
                INSERT INTO activity_log (user_id, action, timestamp)
                VALUES (?, ?, datetime('now'))
            """, (user_id, action))
