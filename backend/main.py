import os

from fastapi import FastAPI
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = FastAPI()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
)


@app.get("/")
def root():
    return {"message": "AI Agent Backend Running"}


@app.get("/chat")
def chat(message: str):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一个AI助手"},
            {"role": "user", "content": message},
        ],
    )
    return {"answer": response.choices[0].message.content}
