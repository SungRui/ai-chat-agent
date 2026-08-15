from agent.agent_status import AgentStatus


class AgentErrorHandler:
    @staticmethod
    def handle(state, error_type, exception, extra=None):
        state.status = AgentStatus.FAILED
        state.error = {"type": error_type, "message": str(exception) or "Unknown error"}

        if extra:
            state.error.update(extra)

    @staticmethod
    def generate_message(state):
        if not state.error:
            return "抱歉，处理过程中出现异常。"

        error_type = state.error.get("type", "unknown_error")

        if error_type == "finalizer_error":
            return "抱歉，生成最终回答时出现异常。"

        if error_type == "tool_error":
            return "抱歉，工具执行过程中出现异常。"

        if error_type == "llm_error":
            return "抱歉，模型调用过程中出现异常。"

        if error_type == "max_iterations_exceeded":
            return "抱歉，任务处理过程超过了最大执行轮数，请稍后重试。"

        return "抱歉，处理过程中出现异常。"
