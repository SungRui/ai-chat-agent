call_count = 0


def retry_test(expression):
    """
    专门用于测试 Tool Retry。

    第一次调用：
        模拟临时性错误

    第二次调用：
        正常返回
    """
    global call_count

    call_count += 1

    print(f"[retry_test] call_count = {call_count}")
    print(f"[retry_test] expression = {expression}")

    if call_count == 1:
        raise ConnectionError("模拟临时性网络错误")

    return f"Retry 成功：{expression}"
