import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db_path = os.path.join(BASE_DIR, "database", "memory.db")

class ConversationMemory:
    def __init__(self):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)

        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,
                content TEXT
            )
            """)

        self.conn.commit()

    def add_message(self, session_id, role, content):
        cursor = self.conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages
            (
              session_id,
              role,
              content
            )
            VALUES
            (?,?,?)
            """,
            (session_id, role, content),
        )

        self.conn.commit()

    def get_messages(self, session_id):
        cursor = self.conn.cursor()

        cursor.execute(
            """
            SELECT role,content
            FROM messages
            WHERE session_id=?
            ORDER BY id
            """,
            (session_id,),
        )

        rows = cursor.fetchall()
        messages = []

        for row in rows:
            messages.append({"role": row[0], "content": row[1]})

        return messages
