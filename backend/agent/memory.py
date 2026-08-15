import os
import sqlite3
import json

"""
__file__：当前文件路径

os.path.abspath(__file__)：
获取当前文件的绝对路径

内层 os.path.dirname：
去掉文件名，得到 agent 目录

外层 os.path.dirname：
得到 backend 目录

所以 BASE_DIR 就是 backend 项目根目录
"""

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

db_path = os.path.join(
    BASE_DIR,
    "database",
    "memory.db",
)


class ConversationMemory:

    def __init__(self):
        """
        SQLite 默认：
        一个线程创建的连接，只能这个线程使用。

        FastAPI 可能存在多个线程处理请求，
        所以这里关闭 SQLite 的线程检查。

        注意：
        check_same_thread=False
        只是允许跨线程使用这个连接，
        并不意味着 SQLite 自动解决了并发安全问题。
        """

        self.conn = sqlite3.connect(
            db_path,
            check_same_thread=False,
        )

        self.create_table()

    def create_table(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,
                content TEXT,
                tool_call_id TEXT,
                tool_calls TEXT,
                tool_name TEXT
            )
            """)

        self.conn.commit()

    def add_message(
        self,
        session_id,
        role,
        content,
        tool_call_id=None,
        tool_calls=None,
        tool_name=None,
    ):
        """
        保存一条消息。

        tool_calls：
        Python 对象不能直接保存到 SQLite，
        所以转换成 JSON 字符串。
        """

        if tool_calls is not None:
            tool_calls = json.dumps(tool_calls)

        cursor = self.conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages
            (
                session_id,
                role,
                content,
                tool_call_id,
                tool_calls,
                tool_name
            )
            VALUES
            (?, ?, ?, ?, ?, ?)
            """,
            (
                session_id,
                role,
                content,
                tool_call_id,
                tool_calls,
                tool_name,
            ),
        )

        self.conn.commit()

    def add_tool_message(
        self,
        session_id,
        tool_call_id,
        tool_name,
        content,
    ):
        """
        保存一条 Tool Message。

        Tool Message 可能是：

        1. 正常 Tool 执行结果
        2. Tool 执行失败后的 Recovery Message
        """

        self.add_message(
            session_id=session_id,
            role="tool",
            content=content,
            tool_call_id=tool_call_id,
            tool_name=tool_name,
        )

    def get_messages(self, session_id):

        cursor = self.conn.cursor()

        cursor.execute(
            """
            SELECT
                role,
                content,
                tool_call_id,
                tool_calls,
                tool_name
            FROM messages
            WHERE session_id=?
            ORDER BY id
            """,
            (session_id,),
        )

        rows = cursor.fetchall()

        messages = []

        for row in rows:

            role = row[0]
            content = row[1]
            tool_call_id = row[2]
            tool_calls = row[3]
            tool_name = row[4]

            # 创建基础 Message
            message = {
                "role": role,
                "content": content,
            }

            # Tool Message
            if tool_call_id:
                message["tool_call_id"] = tool_call_id

            # Assistant Tool Calls
            if tool_calls:
                message["tool_calls"] = json.loads(tool_calls)

            # Tool 名称
            if tool_name:
                message["name"] = tool_name

            messages.append(message)

        return messages
