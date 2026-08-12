from llm import client

response = client.chat.completions.create(
    model="deepseek-chat", messages=[{"role": "user", "content": "计算123+456"}]
)

print(response)
