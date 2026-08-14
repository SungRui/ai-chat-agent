class AgentErrorHandler:
    @staticmethod
    def handle(state, error_type, exception, extra=None):
        state.status = "failed"
        state.error = {"type": error_type, "message": str(exception) or "Unknown error"}

        if extra:
            state.error.update(extra)

    @staticmethod
    def generate_message(state):
        if not state.error:
            return "抱歉，未知错误"

        error_type = state.error.get("type", "unknown_error")

        message = state.error.get("message", "Unknown error")

        return f"""
        抱歉，处理过程中出现错误。

        错误类型：{error_type}

        原因：{message}
        """
