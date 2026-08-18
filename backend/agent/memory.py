import json
from database.db import get_connection


class ConversationMemory:

    def __init__(self):
        """
        初始化 Conversation Memory。
        数据库连接统一由 database.db 提供。
        """

        self.conn = get_connection()

        self.create_table()

    def create_table(self):

        cursor = self.conn.cursor()

        # 1. Conversation Memory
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

        # 2. Agent Run
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS agent_runs(
                run_id TEXT PRIMARY KEY,
                session_id TEXT NOT NULL,
                status TEXT NOT NULL,
                started_at TEXT NOT NULL,
                finished_at TEXT
            )
            """)

        # 3. Agent Execution Trace
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS agent_trace_events(
                event_id TEXT PRIMARY KEY,
                run_id TEXT NOT NULL,
                event_type TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                data TEXT,
                FOREIGN KEY(run_id)
                    REFERENCES agent_runs(run_id)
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
