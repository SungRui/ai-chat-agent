from openai import OpenAI
from config import DEEPSEEK_API_KEY

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",
    timeout=30,
)


def chat_with_ai(messages):
    # 发送给模型
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
    )

    return response.choices[0].message.content
