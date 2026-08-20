from tools.base import ToolDefinition, ToolMetadata
from tools.calculator import calculate
from tools.bmi import calculate_bmi
from tools.datetime_tool import get_current_datetime
from tools.json_tool import json_tool
from tools.web_search import web_search
from tools.file_reader import file_reader
from tools.test_recovery_tool import recovery_test
from tools.retry_test_tool import retry_test
from tools.retry_exhausted_tool import retry_exhausted
from tools.loop_test_tool import loop_test
from tools.unknown_error_tool import unknown_error

TOOLS: dict[str, ToolDefinition] = {
    "calculator": ToolDefinition(
        metadata=ToolMetadata(
            name="calculator",
            description="数学计算工具，用于计算数学表达式",
            category="computation",
            version="1.0.0",
            risk_level="low",
            timeout=5,
            permission="public",
        ),
        function=calculate,
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "需要计算的数学表达式，例如 1+1",
                }
            },
            "required": ["expression"],
        },
    ),
    "bmi_calculator": ToolDefinition(
        metadata=ToolMetadata(
            name="bmi_calculator",
            description="根据用户的身高和体重计算BMI",
            category="computation",
            version="1.0.0",
            risk_level="low",
            timeout=5,
            permission="public",
        ),
        function=calculate_bmi,
        parameters={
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
    ),
    "datetime": ToolDefinition(
        metadata=ToolMetadata(
            name="datetime",
            description="获取当前日期和时间",
            category="datetime",
            version="1.0.0",
            risk_level="low",
            timeout=5,
            permission="public",
        ),
        function=get_current_datetime,
        parameters={
            "type": "object",
            "properties": {},
            "required": [],
        },
    ),
    "json_tool": ToolDefinition(
        metadata=ToolMetadata(
            name="json_tool",
            description="解析 JSON 数据并读取指定字段",
            category="data",
            version="1.0.0",
            risk_level="low",
            timeout=5,
            permission="public",
        ),
        function=json_tool,
        parameters={
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": [
                        "parse",
                        "get",
                    ],
                    "description": "JSON 操作类型",
                },
                "data": {
                    "type": "string",
                    "description": "JSON 字符串",
                },
                "path": {
                    "type": [
                        "string",
                        "null",
                    ],
                    "description": "要读取的字段路径，例如 user.name",
                },
            },
            "required": [
                "operation",
                "data",
            ],
        },
    ),
    "web_search": ToolDefinition(
        metadata=ToolMetadata(
            name="web_search",
            description="在互联网中搜索与用户问题相关的信息",
            category="web",
            version="1.0.0",
            risk_level="medium",
            timeout=10,
            permission="network.search",
        ),
        function=web_search,
        parameters={
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "需要搜索的问题或关键词",
                },
                "max_results": {
                    "type": "integer",
                    "description": "最多返回多少条搜索结果",
                    "minimum": 1,
                    "maximum": 10,
                    "default": 5,
                },
            },
            "required": ["query"],
        },
    ),
    "file_reader": ToolDefinition(
        metadata=ToolMetadata(
            name="file_reader",
            description="读取 Agent 允许访问目录中的文本文件",
            category="file",
            version="1.0.0",
            risk_level="medium",
            timeout=5,
            permission="filesystem.read",
        ),
        function=file_reader,
        parameters={
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": (
                        "相对于 Agent 文件目录的文本文件路径，"
                        "例如 sample.txt 或 docs/example.txt"
                    ),
                }
            },
            "required": ["path"],
        },
    ),
    "recovery_test": ToolDefinition(
        metadata=ToolMetadata(
            name="recovery_test",
            description="用于测试 Agent Tool Error Recovery 的测试工具",
            category="testing",
            version="1.0.0",
            risk_level="low",
            timeout=5,
        ),
        function=recovery_test,
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "测试表达式",
                }
            },
            "required": ["expression"],
        },
    ),
    "retry_test": ToolDefinition(
        metadata=ToolMetadata(
            name="retry_test",
            description="用于测试 Agent Tool Retry 机制的测试工具",
            category="testing",
            version="1.0.0",
            risk_level="low",
            timeout=5,
        ),
        function=retry_test,
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "测试表达式",
                }
            },
            "required": ["expression"],
        },
    ),
    "retry_exhausted": ToolDefinition(
        metadata=ToolMetadata(
            name="retry_exhausted",
            description="用于测试 Tool Retry 次数耗尽的测试工具",
            category="testing",
            version="1.0.0",
            risk_level="low",
            timeout=5,
        ),
        function=retry_exhausted,
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "测试表达式",
                }
            },
            "required": ["expression"],
        },
    ),
    "loop_test": ToolDefinition(
        metadata=ToolMetadata(
            name="loop_test",
            description="用于测试 Agent 最大执行轮数的测试工具",
            category="testing",
            version="1.0.0",
            risk_level="low",
            timeout=5,
        ),
        function=loop_test,
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "测试表达式",
                }
            },
            "required": ["expression"],
        },
    ),
    "unknown_error": ToolDefinition(
        metadata=ToolMetadata(
            name="unknown_error",
            description="用于测试未知异常处理的测试工具",
            category="testing",
            version="1.0.0",
            risk_level="low",
            timeout=5,
        ),
        function=unknown_error,
        parameters={
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "测试表达式",
                }
            },
            "required": ["expression"],
        },
    ),
}


def get_tool(name):
    definition = TOOLS.get(name)

    if not definition:
        return None
    return definition.function


def get_tool_definition(name):
    return TOOLS.get(name)


def list_tools():
    return list(TOOLS.values())


def build_tools_schema():
    return [tool.to_openai_schema() for tool in TOOLS.values()]


def register_tool(tool: ToolDefinition):
    name = tool.metadata.name

    if not name:
        raise ValueError("tool name cannot be empty")

    if name in TOOLS:
        raise ValueError(f"tool {name} already registered")
    TOOLS[name] = tool


def unregister_tool(name: str):
    if name not in TOOLS:
        raise ValueError(f"tool {name} not found")
    del TOOLS[name]


def has_tool(name: str) -> bool:
    return name in TOOLS
