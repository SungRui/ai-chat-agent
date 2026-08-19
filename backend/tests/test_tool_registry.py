from tools.base import ToolDefinition, ToolMetadata
from tools.registry import (
    get_tool,
    get_tool_definition,
    list_tools,
    build_tools_schema,
    register_tool,
    unregister_tool,
    has_tool,
)


def demo_tool(message: str):
    return f"hello {message}"


def main():
    print("=== Tool Registry Test ===")

    # 1. 查看现有 Tool
    tools = list_tools()

    print("\n[1] Registered tools:")
    for tool in tools:
        print(
            tool.metadata.name,
            tool.metadata.category,
            tool.metadata.version,
        )

    # 2. 查询 Tool
    print("\n[2] Check calculator:")
    print("has_tool:", has_tool("calculator"))
    print("get_tool:", get_tool("calculator"))
    print(
        "definition:",
        get_tool_definition("calculator"),
    )

    # 3. Schema
    print("\n[3] OpenAI schema:")
    schemas = build_tools_schema()

    for schema in schemas:
        print(schema["function"]["name"])

    # 4. 动态注册
    print("\n[4] Register demo tool:")

    demo_definition = ToolDefinition(
        metadata=ToolMetadata(
            name="demo_tool",
            description="Registry dynamic registration test tool",
            category="testing",
            version="1.0.0",
        ),
        function=demo_tool,
        parameters={
            "type": "object",
            "properties": {
                "message": {
                    "type": "string",
                    "description": "测试消息",
                }
            },
            "required": ["message"],
        },
    )

    register_tool(demo_definition)

    print("has_tool:", has_tool("demo_tool"))

    tool = get_tool("demo_tool")

    print("execute:", tool(message="Agent"))

    # 5. Schema 是否自动出现
    schemas = build_tools_schema()

    print(
        "schema exists:",
        any(item["function"]["name"] == "demo_tool" for item in schemas),
    )

    # 6. 删除
    print("\n[5] Unregister demo tool:")

    unregister_tool("demo_tool")

    print("has_tool:", has_tool("demo_tool"))

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
