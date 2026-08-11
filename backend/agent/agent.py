from agent.memory import ConversationMemory
from llm import chat_with_ai
from prompt_loader import load_prompt
from tools.tool_manager import call_tool
from agent.decision import decide


class Agent:
    def __init__(self):
        self.memory = ConversationMemory()
        self.system_prompt = {"role": "system", "content": load_prompt()}

    def run(self, session_id, message):
        self.memory.add_message(session_id, "user", message)

        action = decide(message)

        if action == "calculator":
            expression = message.replace("计算", "").strip()

            result = call_tool("calculator", {"expression": expression})

            answer = f"计算结果是：{result}"
        else:
            history = self.memory.get_messages(session_id)

            messages = [self.system_prompt]

            messages.extend(history)
            answer = chat_with_ai(messages)

        self.memory.add_message(session_id, "assistant", answer)

        return answer
