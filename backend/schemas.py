from pydantic import BaseModel


class ChatRequest(BaseModel):
    seesion_id: str
    message: str


class ChatResponse(BaseModel):
    answer: str
