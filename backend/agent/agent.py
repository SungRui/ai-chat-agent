from agent.memory import ConversationMemory
from agent.reasoner import Reasoner
from agent.executor import ToolExecutor
from agent.finalizer import Finalizer
from agent.state import AgentState
from agent.error_handler import AgentErrorHandler
from agent.recovery import RecoveryManager

# 加载prompt
from prompt_loader import load_prompt


class Agent:
    def __init__(self):
        # 初始化记忆模块
        # Agent实例创建时只初始化一次
        self.memory = ConversationMemory()
        self.reasoner = Reasoner()
        self.executor = ToolExecutor()
        self.finalizer = Finalizer()
        self.recovery = RecoveryManager()
        # 系统提示词
        self.system_prompt = {
            "role": "system",
            "content": load_prompt("prompts", "assistant.txt"),
        }

    def run(self, session_id, message):
        # 1. 保存用户消息
        self.memory.add_message(session_id, "user", message)
        # 2. 获取历史消息
        history = self.memory.get_messages(session_id)

        # 构造发送给LLM的messages
        state = AgentState(system_prompt=self.system_prompt, history=history)

        while state.status == "running":
            if state.iteration >= state.max_iterations:
                state.status = "max_iterations_exceeded"
                break

            state.iteration += 1
            print(f"========== 第 {state.iteration} 轮 ==========")
            response = self.reasoner.think(state.messages)

            if not response.tool_calls:
                state.answer = response.content
                state.status = "completed"
                break

            state.messages.append(response)

            tool_calls_data = []
            for tool_call in response.tool_calls:
                tool_calls_data.append(
                    {
                        "id": tool_call.id,
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments,
                    }
                )

            self.memory.add_message(
                session_id, "assistant", None, tool_calls=tool_calls_data
            )

            for tool_call in response.tool_calls:
                tool_result = self.executor.execute(tool_call)

                if tool_result["success"]:
                    state.tool_history.append(
                        {
                            "tool": tool_result["tool_name"],
                            "input": tool_result["args"],
                            "output": tool_result["result"],
                        }
                    )

                    tool_message = self.executor.build_message(
                        tool_call, tool_result["result"]
                    )
                    state.messages.append(tool_message)
                    memory_tool_result = str(tool_result["result"])
                else:
                    recovery = self.recovery.handle(tool_result)

                    if recovery["action"] == "llm_fix":
                        state.messages.append(recovery["message"])
                        continue
                    elif recovery["action"] == "explain":
                        state.status = "failed"
                        state.error = {
                            "type": "tool_error",
                            "message": recovery["message"],
                        }
                        break
                    else:
                        state.status = "failed"

                        state.error = {
                            "type": "tool_error",
                            "message": recovery["message"],
                        }

                    # 保存失败记录
                    state.tool_history.append(
                        {
                            "tool": tool_result["tool_name"],
                            "input": tool_result["args"],
                            "error": tool_result["error"],
                        }
                    )
                    break

                self.memory.add_message(
                    session_id,
                    "tool",
                    memory_tool_result,
                    tool_call.id,
                    tool_name=tool_call.function.name,
                )

        if state.status != "completed":
            try:
                state.answer = self.finalizer.generate(message, state.tool_history)

            except Exception as e:
                AgentErrorHandler.handle(state, "finalizer_error", e)
                state.answer = "抱歉，处理过程中出现异常。"

        if state.status == "failed":
            state.answer = AgentErrorHandler.generate_message(state)

        self.memory.add_message(session_id, "assistant", state.answer)

        return state.answer


"""
当前版本agent流程图：
用户输入
   |
   ↓
Memory
   |
   ↓
messages
   |
   ↓
Reasoner
   |
   |
   +------------+
   |            |
有tool_call     没tool_call
   |            |
   ↓            ↓
Executor       answer
   |
   ↓
tool result
   |
   ↓
messages追加
   |
   ↓
下一轮Reasoner


循环结束
   |
   |
   +----------------+
   |                |
finished=True   finished=False
   |                |
   ↓                ↓
直接返回answer    Finalizer总结
"""
