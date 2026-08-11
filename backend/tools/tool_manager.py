from tools.registry import get_tool


def call_tool(name, args):
    tool = get_tool(name)

    if not tool:
        return "工具不存在"

    return tool(**args)
