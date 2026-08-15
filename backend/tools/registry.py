from tools.calculator import calculate

TOOLS = {"calculator": calculate}


def get_tool(name):
    return TOOLS.get(name)
