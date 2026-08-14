from agent.error_classifier import ErrorClassifier


class RecoveryManager:

    def handle(self, tool_result):
        strategy = ErrorClassifier.classify(tool_result["error_type"])

        print("recovery strategy:", strategy)

        if strategy == "llm_fix":
            return {
                "action": "llm_fix",
                "message": self.build_llm_fix_message(tool_result),
            }
        elif strategy == "explain":
            return {"action": "explain", "message": tool_result["error"]}
        else:
            return {"action": "fail", "message": tool_result["error"]}

    def build_llm_fix_message(self, tool_result):
        return {
            "role": "tool",
            "content": f"""
            工具执行失败。

            工具：{tool_result["tool_name"]}

            输入：{tool_result["args"]}

            错误类型：{tool_result["error_type"]}

            错误：{tool_result["error"]}

            请重新分析问题，并修正参数后再次调用工具。
            """,
            "tool_call_id": tool_result["tool_call_id"],
            "name": tool_result["tool_name"],
        }
