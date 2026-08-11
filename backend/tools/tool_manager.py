from tools.calculator import calculator

tools = {"calculator": calculator}


def call_tool(tool_name, params):
    tool = tools.get(tool_name)

    if not tool:
        return "工具不存在"

    return tool(**params)
