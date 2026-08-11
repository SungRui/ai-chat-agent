from fastapi import FastAPI, HTTPException

from schemas import ChatRequest, ChatResponse
from llm import chat_with_ai

app = FastAPI(title="AI Agent Backend", version="1.0")


@app.get("/")
def root():
    return {"message": "AI Agent Backend Running"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = chat_with_ai(request.message)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
