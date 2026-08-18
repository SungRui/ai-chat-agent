"""
项目入口文件

FastAPI负责提供HTTP接口。
浏览器/前端发送请求 -> FastAPI -> Agent -> LLM/Tools -> 返回结果
用户 -> main.py -> agent.run() -> Agent内部处理 -> 返回答案 -> main.py -> 用户
main.py不关心：
LLM怎么调用。
工具怎么执行。
记忆怎么保存。
它只负责：
接待 + 转发。
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from api.trace import router as trace_router

from schemas.schemas import ChatRequest, ChatResponse
from agent.agent import Agent

# 创建Web服务实例
app = FastAPI(title="AI Agent Backend", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # 允许所有来源
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有方法
    allow_headers=["*"],  # 允许所有请求头
)
app.include_router(trace_router)

# Agent对象只初始化一次
agent = Agent()


@app.get("/")
def root():
    # 健康检查接口
    return {"message": "AI Agent Backend Running"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    对话接口。

    request中包含:
    - session_id: 用户会话ID
    - message: 用户输入
    """
    try:
        # 把任务交给Agent。
        answer = agent.run(request.session_id, request.message)
        return {"answer": answer}
    except Exception as e:
        # 实际生产环境应该记录日志，而不是直接暴露错误
        raise HTTPException(status_code=500, detail="Internal Server Error")
