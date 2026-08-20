import uuid
import json
from agent.memory import ConversationMemory
from agent.reasoner import Reasoner
from agent.executor import ToolExecutor
from agent.state import AgentState
from agent.error_handler import AgentErrorHandler
from agent.recovery import RecoveryManager
from agent.agent_status import AgentStatus
from execution_trace.recorder import TraceRecorder
from execution_trace.repository import TraceRepository
from tools.selector import ToolSelector
from tools.permission import PermissionContext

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
        self.trace_repository = TraceRepository()
        self.tool_selector = ToolSelector(top_k=1)
        self.permission_context = PermissionContext(
            permissions=frozenset({"public", "network.search", "filesystem.read"})
        )

        # 系统提示词
        self.system_prompt = {
            "role": "system",
            "content": load_prompt("prompts", "assistant.txt"),
        }

    def run(self, session_id, message):

        run_id = str(uuid.uuid4())
        trace = TraceRecorder(
            run_id=run_id, session_id=session_id, repository=self.trace_repository
        )

        trace.start_run()
        trace.record("run_started", {"session_id": session_id, "message": message})

        # 1. 保存用户消息
        self.memory.add_message(session_id, "user", message)

        # 2. 获取历史消息
        history = self.memory.get_messages(session_id)
        trace.record(
            "memory_loaded", {"message_count": len(history), "messages": history}
        )

        # 3. 根据本次用户请求选择相关 Tools
        selected_tools = self.tool_selector.select_schemas(message)

        print(
            "[Tool Selection]",
            [tool["function"]["name"] for tool in selected_tools],
        )

        # 4. 创建 Agent State
        state = AgentState(system_prompt=self.system_prompt, history=history)

        # 5. Agent 主循环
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
                trace.record(
                    "llm_called",
                    {
                        "iteration": state.iteration,
                        "message_count": len(state.messages),
                    },
                )
                # 6. Reasoner：让 LLM 决定下一步
                response = self.reasoner.think(state.messages, tools=selected_tools)
                trace.record(
                    "llm_response",
                    {
                        "iteration": state.iteration,
                        "has_tool_calls": bool(response.tool_calls),
                        "tool_call_count": len(response.tool_calls or []),
                        "content": response.content,
                        "tool_calls": [
                            {
                                "id": tool_call.id,
                                "name": tool_call.function.name,
                                "arguments": json.loads(tool_call.function.arguments),
                            }
                            for tool_call in (response.tool_calls or [])
                        ],
                    },
                )
            except Exception as e:
                AgentErrorHandler.handle(state, "llm_error", e)
                break

            # 7. LLM 直接回答
            if not response.tool_calls:
                state.answer = response.content or "抱歉，模型没有返回有效回答。"
                state.status = AgentStatus.COMPLETED
                break

            # 8. 保存 Assistant Tool Call Message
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
            # 9. 执行 Tool Calls
            for tool_call in response.tool_calls:

                try:
                    tool_arguments = json.loads(tool_call.function.arguments)
                except (TypeError, json.JSONDecodeError):
                    tool_arguments = tool_call.function.arguments

                trace.record(
                    "tool_call_requested",
                    {
                        "iteration": state.iteration,
                        "tool_call_id": tool_call.id,
                        "tool_name": tool_call.function.name,
                        "arguments": tool_arguments,
                    },
                )
                tool_result = self.executor.execute(tool_call)
                trace.record(
                    "tool_executed",
                    {
                        "iteration": state.iteration,
                        "tool_call_id": tool_call.id,
                        "tool_name": tool_result["tool_name"],
                        "arguments": tool_result["args"],
                        "result": tool_result.get("result"),
                        "success": tool_result["success"],
                    },
                )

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
                    trace.record(
                        "tool_failed",
                        {
                            "iteration": state.iteration,
                            "tool_call_id": tool_result["tool_call_id"],
                            "tool_name": tool_result["tool_name"],
                            "arguments": tool_result.get("args"),
                            "error": tool_result["error"],
                        },
                    )
                    # 保存失败的 Tool 执行记录
                    state.tool_history.append(
                        {
                            "tool": tool_result["tool_name"],
                            "input": tool_result["args"],
                            "error": tool_result["error"],
                        }
                    )

                    trace.record(
                        "recovery_started",
                        {
                            "iteration": state.iteration,
                            "tool_name": tool_result["tool_name"],
                        },
                    )
                    recovery = self.recovery.handle(tool_result)
                    trace.record(
                        "recovery_action",
                        {
                            "iteration": state.iteration,
                            "action": recovery["action"],
                        },
                    )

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
        # 10. Agent 非正常结束
        if state.status in (
            AgentStatus.FAILED,
            AgentStatus.MAX_ITERATIONS,
        ):
            state.answer = AgentErrorHandler.generate_message(state)

        # 11. 保存最终 Assistant Answer
        self.memory.add_message(session_id, "assistant", state.answer)
        trace.record(
            "final_answer",
            {"status": state.status.value, "answer": state.answer},
        )

        trace.record(
            "run_finished",
            {"status": state.status.value, "iteration": state.iteration},
        )

        trace.finish_run(state.status.value)

        return state.answer
