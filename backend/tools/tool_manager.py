from tools.registry import get_tool


def call_tool(name, args):
    tool = get_tool(name)

    if not tool:
        raise Exception(f"tool {name} not found")

    return tool(**args)
