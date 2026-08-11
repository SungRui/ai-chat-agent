from llm import chat_with_ai
from prompt_loader import load_prompt


class Planner:

    def __init__(self):
        self.prompt = load_prompt("prompts", "planner_prompt.txt")

    def plan(self, message):

        messages = [
            {"role": "system", "content": self.prompt},
            {"role": "user", "content": message},
        ]

        result = chat_with_ai(messages)

        return result
