tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "数学计算工具，用于计算数学表达式",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "需要计算的数学表达式，例如 1+1",
                    }
                },
                "required": ["expression"],
            },
        },
    }
]
