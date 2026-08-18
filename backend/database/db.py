import os
import sqlite3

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


def get_connection():
    """
    创建 SQLite 数据库连接。

    check_same_thread=False：
    允许 FastAPI 不同线程使用这个连接。

    注意：
    这只是关闭 SQLite 的线程检查，
    不代表自动解决并发安全问题。
    """

    conn = sqlite3.connect(
        db_path,
        check_same_thread=False,
    )
    return conn
