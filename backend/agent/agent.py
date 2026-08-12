from agent.memory import ConversationMemory

# 作用：调用大模型
from llm import chat_with_ai

# 加载prompt
from prompt_loader import load_prompt

# 工具执行器
from tools.tool_manager import call_tool

# 工具定义
from tools.schema import tools

import json


class Agent:
    def __init__(self):
        # 初始化记忆模块
        # Agent实例创建时只初始化一次
        self.memory = ConversationMemory()
        # 系统提示词
        self.system_prompt = {
            "role": "system",
            "content": load_prompt("prompts", "assistant.txt"),
        }

    def run(self, session_id, message):
        """
        Agent核心执行流程

        用户输入
            |
            ↓
        LLM判断是否调用工具
            |
            ↓
        工具执行
            |
            ↓
        LLM总结
            |
            ↓
        返回结果
        """

        # ===============================
        # 1. 保存用户消息
        # ===============================
        self.memory.add_message(session_id, "user", message)
        # ===============================
        # 2. 获取历史消息
        # ===============================
        history = self.memory.get_messages(session_id)

        # 构造发送给LLM的messages
        messages = [self.system_prompt]
        messages.extend(history)

        # ===============================
        # 3. 第一次调用LLM
        # ===============================
        response = chat_with_ai(messages, tools)

        # ===============================
        # 4. 判断是否需要调用工具
        # ===============================
        if response.tool_calls:
            tool_call = response.tool_calls[0]

            tool_calls_data = []
            # 保存工具调用信息
            for tool in response.tool_calls:
                tool_calls_data.append(
                    {
                        "id": tool.id,
                        "name": tool.function.name,
                        "arguments": tool.function.arguments,
                    }
                )
            # ===============================
            # 保存 assistant tool_call
            # ===============================
            self.memory.add_message(
                session_id, "assistant", None, tool_call.id, tool_calls_data
            )

            # 将assistant工具调用加入上下文
            messages.append(response)

            # ===============================
            # 5. 执行工具
            # ===============================
            for tool_call in response.tool_calls:
                tool_name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)

                result = call_tool(tool_name, args)

                # 保存tool执行结果
                self.memory.add_message(
                    session_id, "tool", str(result), tool_call.id, tool_name=tool_name
                )
                # 把工具结果告诉LLM
                messages.append(
                    {
                        "role": "tool",
                        "content": str(result),
                        "tool_call_id": tool_call.id,
                    }
                )

            # ===============================
            # 6. 第二次调用LLM
            # ===============================
            final_response = chat_with_ai(messages)

            answer = final_response.content
        else:
            # ===============================
            # 普通聊天
            # ===============================
            answer = response.content
        # ===============================
        # 7. 保存最终AI回复
        # ===============================
        self.memory.add_message(session_id, "assistant", answer)

        return answer
