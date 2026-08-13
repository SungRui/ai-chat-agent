import json
from tools.tool_manager import call_tool


class ToolExecutor:
    def execute(self, tool_call):
        """
        执行 LLM 返回的单个工具调用。

        tool_call 中包含：
        - 工具名称
        - 工具参数

        本方法负责：
        1. 获取工具名称
        2. 解析工具参数
        3. 调用 Tool Manager
        4. 返回工具执行结果
        """
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        result = call_tool(tool_name, args)

        print("tool_name:", tool_name)
        print("arguments:", args)
        print("result:", result)

        return {"tool_name": tool_name, "args": args, "result": result}

    def build_message(self, tool_call, result):
        """
        构造一条 Tool Message。

        Tool Message 用来告诉 LLM：
        刚才请求调用的工具已经执行完成，
        这是工具返回的结果。

        参数：
            tool_call:
                LLM 返回的工具调用对象

            result:
                工具实际执行后的结果
        """
        return {
            "role": "tool",
            "content": str(result),
            "tool_call_id": tool_call.id,
            "name": tool_call.function.name,
        }
