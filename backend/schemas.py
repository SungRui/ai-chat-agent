"""
接口数据模型。

Pydantic会帮助FastAPI:
1. 校验输入格式
2. 自动生成接口文档
"""

from pydantic import BaseModel


class ChatRequest(BaseModel):
    # 一次聊天属于哪个会话
    session_id: str

    # 用户发送的问题
    message: str


class ChatResponse(BaseModel):
    # Agent最终返回给用户的答案
    answer: str
