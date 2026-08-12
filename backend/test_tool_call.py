from llm import client
from tools.schema import tools

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "计算123+456"}],
    tools=tools,
)

message = response.choices[0].message

print(message)
