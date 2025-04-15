import sqlite3
import matplotlib.pyplot as plt
import pandas as pd
from io import BytesIO
from datetime import datetime, timedelta
import openpyxl

class AdminService:
    def __init__(self, db_path: str = "users.db"):
        self.conn = sqlite3.connect(db_path)
        self._create_tables()

    def _create_tables(self):
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS banned_users (
                    user_id INTEGER PRIMARY KEY
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS activity_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    action TEXT,
                    timestamp TEXT
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS bot_settings (
                    key TEXT PRIMARY KEY,
                    value TEXT
                )
            """)

    def get_user_activity_stats(self, days: int = 7):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT strftime('%Y-%m-%d', timestamp) as day, 
                   COUNT(*) as activity_count
            FROM activity_log
            WHERE date(timestamp) >= date('now', ?)
            GROUP BY day
            ORDER BY day
        """, (f"-{days} days",))
        return cursor.fetchall()

    def get_peak_usage_hours(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT strftime('%H', timestamp) as hour, 
                   COUNT(*) as activity_count
            FROM activity_log
            GROUP BY hour
            ORDER BY activity_count DESC
            LIMIT 5
        """)
        return cursor.fetchall()

    def generate_growth_chart(self, days: int = 30):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT strftime('%Y-%m-%d', join_datetime) as day, 
                   COUNT(*) as new_users
            FROM users
            WHERE date(join_datetime) >= date('now', ?)
            GROUP BY day
            ORDER BY day
        """, (f"-{days} days",))
        
        data = cursor.fetchall()
        if not data:
            return None
            
        df = pd.DataFrame(data, columns=['Day', 'New Users'])
        plt.figure(figsize=(10, 5))
        plt.plot(df['Day'], df['New Users'])
        plt.title('User Growth')
        plt.xlabel('Date')
        plt.ylabel('New Users')
        plt.xticks(rotation=45)
        
        buf = BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        return buf

    def export_to_csv(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        
        cursor.execute("SELECT * FROM activity_log")
        logs = cursor.fetchall()
        
        users_df = pd.DataFrame(users, columns=['id', 'first_name', 'last_name', 'username', 'language_code', 'step', 'join_datetime'])
        logs_df = pd.DataFrame(logs, columns=['id', 'user_id', 'action', 'timestamp'])
        
        buf = BytesIO()
        with pd.ExcelWriter(buf) as writer:
            users_df.to_excel(writer, sheet_name='Users')
            logs_df.to_excel(writer, sheet_name='Activity Logs')
        buf.seek(0)
        return buf