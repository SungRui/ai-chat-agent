from openai import OpenAI
from openai.types.chat import ChatCompletion
from config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL, LLM_TIMEOUT

client = OpenAI(
    api_key=LLM_API_KEY,
    base_url=LLM_BASE_URL,
    timeout=LLM_TIMEOUT,
)


def chat_with_ai(messages, tools=None):
    params = {"model": LLM_MODEL, "messages": messages}
    if tools:
        params["tools"] = tools
    # 发送给模型
    response: ChatCompletion = client.chat.completions.create(**params)

    return response.choices[0].message
