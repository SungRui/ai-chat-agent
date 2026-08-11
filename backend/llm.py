from openai import OpenAI
from config import DEEPSEEK_API_KEY

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",
    timeout=30,
)


def chat_with_ai(messages, tools=None):
    # 发送给模型
    response = client.chat.completions.create(
        model="deepseek-chat", messages=messages, tools=tools
    )

    return response.choices[0].message.content
