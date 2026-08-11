from fastapi import FastAPI, HTTPException

from schemas import ChatRequest, ChatResponse
from agent.agent import Agent

app = FastAPI(title="AI Agent Backend", version="1.0")

agent = Agent()


@app.get("/")
def root():
    return {"message": "AI Agent Backend Running"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = agent.run(request.seesion_id, request.message)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
