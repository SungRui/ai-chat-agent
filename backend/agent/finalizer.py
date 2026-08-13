from llm import chat_with_ai
from prompt_loader import load_prompt


class Finalizer:
    def generate(self, user_message, tool_history):
        messages = [
            {
                "role": "system",
                "content": load_prompt("prompts", "final_prompt.txt"),
            },
            {"role": "user", "content": user_message},
            {
                "role": "user",
                "content": f"""
                已完成执行记录：

                {tool_history}

                请生成最终回答。
                """,
            },
        ]

        response = chat_with_ai(messages)

        return response.content
