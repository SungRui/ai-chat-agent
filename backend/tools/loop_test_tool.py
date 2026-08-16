call_count = 0


def loop_test(expression):
    """
    专门用于测试 Max Iterations。

    每次调用都成功。
    """

    global call_count

    call_count += 1

    print(f"[loop_test] call_count = {call_count}")
    print(f"[loop_test] expression = {expression}")

    return f"Loop Test Success: {expression}"
