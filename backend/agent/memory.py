import os
import sqlite3
import json

"""
__file__：当前文件路径，比如:/Users/songrui/persionalProject/ai-agent-projects/ai-chat-agent/backend/agent/memory.py
os.path.abspath(__file__)：获取绝对路径，比如:/Users/songrui/persionalProject/ai-agent-projects/ai-chat-agent/backend/agent/memory.py
内层os.path.dirname：去掉文件名，得到:/Users/songrui/persionalProject/ai-agent-projects/ai-chat-agent/backend/agent
外层os.path.dirname：得到:/Users/songrui/persionalProject/ai-agent-projects/ai-chat-agent/backend
所以BASE_DIR就是项目根目录
"""
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# /Users/songrui/persionalProject/ai-agent-projects/ai-chat-agent/backend/database/memory.db
db_path = os.path.join(BASE_DIR, "database", "memory.db")


class ConversationMemory:
    def __init__(self):
        """
        why check_same_thread=False?
        SQLite 默认：一个线程创建的连接，只能这个线程使用。
        但是：FastAPI可能多个请求。例如：用户A->线程1 用户B->线程2
        所以关闭这个限制。
        """

        self.conn = sqlite3.connect(db_path, check_same_thread=False)

        self.create_table()

    def create_table(self):
        # 创建操作数据库的游标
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
        # 提交数据库操作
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
        # 如果 tool_calls 存在
        # 就把 Python 对象转换成 JSON 字符串
        if tool_calls:
            tool_calls = json.dumps(tool_calls)  # json.dumps相当于JSON.stringify
        cursor = self.conn.cursor()

        # (?,?,?)是参数占位符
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
            (?,?,?,?,?,?)
            """,
            (session_id, role, content, tool_call_id, tool_calls, tool_name),
        )

        self.conn.commit()

    def get_messages(self, session_id):
        cursor = self.conn.cursor()

        cursor.execute(
            """
            SELECT role,content,tool_call_id,tool_calls,tool_name
            FROM messages
            WHERE session_id=?
            ORDER BY id
            """,
            (session_id,),
        )

        # 返回的是一个由元组组成的列表，例如：
        # rows = [
        #     ("user", "你好", None, None, None),
        #     ("assistant", None, "call_001", "...", None),
        #     ("tool", "30", "call_001", None, "calculator"),
        # ]
        rows = cursor.fetchall()

        # 准备一个列表
        # 最终这个列表就是我们交给 LLM 的 messages
        messages = []

        for row in rows:
            # row 是一个元组
            #
            # 例如：
            #
            # (
            #     "assistant",
            #     None,
            #     None,
            #     "[...]"
            # )
            #
            # 所以我们可以通过下标获取数据

            role = row[0]
            content = row[1]
            tool_call_id = row[2]
            tool_calls = row[3]
            tool_name = row[4]

            # 创建一条消息
            message = {"role": role, "content": content}

            # 如果数据库里面存在 tool_call_id
            if tool_call_id:
                message["tool_call_id"] = tool_call_id

            # 如果数据库里面存在 tool_calls
            if tool_calls:
                # 数据库中的 JSON 字符串
                #
                #     "[{\"id\":\"call_xxx\" ...}]"
                #
                # 转换成 Python 对象
                saved_tool_calls = json.loads(tool_calls)  # json.loads相当于JSON.parse
                tool_calls_data = []
                for tool in saved_tool_calls:
                    tool_calls_data.append(
                        {
                            "id": tool["id"],
                            "type": "function",
                            "function": {
                                "name": tool["name"],
                                "arguments": tool["arguments"],
                            },
                        }
                    )
                message["tool_calls"] = tool_calls_data

            if tool_name:
                message["name"] = tool_name

            # 把当前消息加入 messages
            messages.append(message)

        return messages
