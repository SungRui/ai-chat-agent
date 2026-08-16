from agent.memory import ConversationMemory
from agent.reasoner import Reasoner
from agent.executor import ToolExecutor
from agent.state import AgentState
from agent.error_handler import AgentErrorHandler
from agent.recovery import RecoveryManager
from agent.agent_status import AgentStatus

# 加载 prompt
from prompt_loader import load_prompt


class Agent:

    def __init__(self):
        # 初始化记忆模块
        # Agent 实例创建时只初始化一次
        self.memory = ConversationMemory()

        self.reasoner = Reasoner()
        self.executor = ToolExecutor()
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

        # 3. 创建 Agent State
        state = AgentState(system_prompt=self.system_prompt, history=history)

        # 4. Agent 主循环
        while state.status == AgentStatus.RUNNING:

            # 检查最大执行轮数
            if state.iteration >= state.max_iterations:
                state.status = AgentStatus.MAX_ITERATIONS

                state.error = {
                    "type": "max_iterations_exceeded",
                    "message": "Agent exceeded maximum iterations",
                }

                break

            # 当前 Reasoning 轮次 +1
            state.iteration += 1

            print(f"========== 第 {state.iteration} 轮 ==========")

            try:
                # 5. Reasoner：让 LLM 决定下一步
                response = self.reasoner.think(state.messages)
            except Exception as e:
                AgentErrorHandler.handle(state, "llm_error", e)
                break

            if response.tool_calls:
                for tool_call in response.tool_calls:
                    print(
                        "LLM tool_call:",
                        tool_call.function.name,
                        tool_call.function.arguments,
                    )
            else:
                print("LLM direct response:", response.content)

            # 6. LLM 直接回答
            if not response.tool_calls:
                state.answer = response.content or "抱歉，模型没有返回有效回答。"
                state.status = AgentStatus.COMPLETED
                break

            # 7. 保存 Assistant Tool Call Message
            state.messages.append(response)

            tool_calls_data = []

            for tool_call in response.tool_calls:
                tool_calls_data.append(
                    {
                        "id": tool_call.id,
                        "type": "function",
                        "function": {
                            "name": tool_call.function.name,
                            "arguments": tool_call.function.arguments,
                        },
                    }
                )

            self.memory.add_message(
                session_id, "assistant", None, tool_calls=tool_calls_data
            )

            should_rethink = False
            # 8. 执行 Tool Calls
            for tool_call in response.tool_calls:

                tool_result = self.executor.execute(tool_call)

                # Tool 执行成功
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

                    # 保存 Tool Message
                    self.memory.add_tool_message(
                        session_id=session_id,
                        tool_call_id=tool_call.id,
                        tool_name=tool_call.function.name,
                        content=str(tool_result["result"]),
                    )

                # Tool 执行失败
                else:
                    # 保存失败的 Tool 执行记录
                    state.tool_history.append(
                        {
                            "tool": tool_result["tool_name"],
                            "input": tool_result["args"],
                            "error": tool_result["error"],
                        }
                    )

                    recovery = self.recovery.handle(tool_result)

                    print("recovery action:", recovery["action"])
                    # Recovery：让 LLM 修正参数
                    if recovery["action"] == "llm_fix":
                        print("🔄 LLM Fix：重新进入 Reasoning")
                        recovery_message = recovery["message"]
                        # 加入当前 Agent 上下文
                        state.messages.append(recovery_message)
                        # 同时保存到 Memory
                        self.memory.add_tool_message(
                            session_id=session_id,
                            tool_call_id=tool_result["tool_call_id"],
                            tool_name=tool_result["tool_name"],
                            content=recovery_message["content"],
                        )
                        # 当前 Tool 失败，需要 LLM 重新思考
                        should_rethink = True
                        # 结束当前这一组 Tool Calls
                        break

                    # Recovery：explain || failed 无法恢复
                    else:
                        state.status = AgentStatus.FAILED
                        state.error = {
                            "type": "tool_error",
                            "message": recovery["message"],
                        }
                        # 保存 Tool Error
                        self.memory.add_tool_message(
                            session_id=session_id,
                            tool_call_id=tool_result["tool_call_id"],
                            tool_name=tool_result["tool_name"],
                            content=tool_result["error"],
                        )
                        break

            if should_rethink:
                continue
        # 9. Agent 非正常结束
        if state.status in (
            AgentStatus.FAILED,
            AgentStatus.MAX_ITERATIONS,
        ):
            state.answer = AgentErrorHandler.generate_message(state)

        # 10. 保存最终 Assistant Answer
        self.memory.add_message(session_id, "assistant", state.answer)

        return state.answer
