from types import SimpleNamespace

from agent.executor import ToolExecutor
from tools.web_search_retry_test import reset


def create_tool_call():
    return SimpleNamespace(
        id="web-search-retry-test-call",
        function=SimpleNamespace(
            name="web_search_retry_test",
            arguments="{}",
        ),
    )


def main():
    print("=== Web Search Executor Retry Test ===")

    reset()

    # 临时注册测试 Tool
    from tools.registry import register_tool, unregister_tool
    from tools.base import ToolDefinition, ToolMetadata

    from tools.web_search_retry_test import (
        web_search_retry_test,
    )

    register_tool(
        ToolDefinition(
            metadata=ToolMetadata(
                name="web_search_retry_test",
                description="Web Search Retry Test Tool",
                category="testing",
                version="1.0.0",
                risk_level="low",
                timeout=5,
            ),
            function=web_search_retry_test,
            parameters={
                "type": "object",
                "properties": {},
                "required": [],
            },
        )
    )

    executor = ToolExecutor(max_retries=2)

    result = executor.execute(create_tool_call())

    print("\nResult:")
    print(result)

    assert result["success"] is True
    assert result["result"]["attempt"] == 3

    unregister_tool("web_search_retry_test")

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
