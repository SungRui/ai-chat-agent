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
    },
    {
        "type": "function",
        "function": {
            "name": "bmi_calculator",
            "description": "根据用户的身高和体重计算BMI",
            "parameters": {
                "type": "object",
                "properties": {
                    "height_cm": {
                        "type": "number",
                        "description": "身高，单位为厘米",
                    },
                    "weight_kg": {
                        "type": "number",
                        "description": "体重，单位为千克",
                    },
                },
                "required": ["height_cm", "weight_kg"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "recovery_test",
            "description": "用于测试 Agent Tool Error Recovery 的测试工具",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "测试表达式",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "retry_test",
            "description": "用于测试 Agent Tool Retry 机制的测试工具",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "测试表达式",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "retry_exhausted",
            "description": "用于测试 Tool Retry 次数耗尽的测试工具",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "测试表达式",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "loop_test",
            "description": "用于测试 Agent 最大执行轮数的测试工具",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "测试表达式",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "unknown_error",
            "description": "用于测试未知异常处理的测试工具",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "测试表达式",
                    }
                },
                "required": ["expression"],
            },
        },
    },
]
