from tools.runtime import ToolRuntime
from tools.permission import PermissionContext


def main():

    print("=== Tool Runtime Permission Test ===")

    # 当前 Agent 权限

    context = PermissionContext(
        permissions=frozenset(
            {
                "public",
                "network.search",
            }
        )
    )

    runtime = ToolRuntime(context)

    # =====================
    # Case 1
    # public tool
    # =====================

    print("\n[1] calculator")

    result = runtime.execute("calculator", {"expression": "1+2"})

    print(result)

    assert result == 3

    # =====================
    # Case 2
    # network tool
    # =====================

    print("\n[2] web_search")

    runtime.check_permission("web_search")

    print("web_search allowed")

    # =====================
    # Case 3
    # denied
    # =====================

    print("\n[3] file_reader")

    try:

        runtime.check_permission("file_reader")

    except Exception as e:

        print("DENIED:")

        print(e)

    else:

        raise AssertionError("permission should fail")

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
