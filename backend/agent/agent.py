from agent.memory import ConversationMemory
from llm import chat_with_ai
from prompt_loader import load_prompt
from tools.tool_manager import call_tool
from agent.planner import Planner


class Agent:
    def __init__(self):
        self.memory = ConversationMemory()
        self.system_prompt = {
            "role": "system",
            "content": load_prompt("prompts", "assistant.txt"),
        }
        self.planner = Planner()

    def run(self, session_id, message):
        # 1. 保存用户消息
        self.memory.add_message(session_id, "user", message)
        # 2. 获取历史
        history = self.memory.get_messages(session_id)

        # 3. Planner规划
        plan = self.planner.plan(message)

        answer = ""
        # 4. 判断是否需要工具
        if plan["tool"]:
            tool_name = plan["tool"]
            args = plan["args"]
            # 执行工具
            result = call_tool(tool_name, args)
            # 暂时直接返回工具结果
            answer = f"调用工具:{tool_name}\n" f"结果:{result}"

        else:
            # 5. 普通LLM回答
            messages = [self.system_prompt]
            messages.extend(history)
            answer = chat_with_ai(messages)
        # 6. 保存AI回复
        self.memory.add_message(session_id, "assistant", answer)

        return answer
