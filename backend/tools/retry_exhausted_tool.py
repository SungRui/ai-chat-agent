call_count = 0


def retry_exhausted(expression):
    """
    专门用于测试 Retry 次数耗尽。

    每一次调用都失败。
    用于验证 max_retries 是否生效。
    """
    global call_count

    call_count += 1

    print(f"[retry_exhausted] call_count = {call_count}")
    print(f"[retry_exhausted] expression = {expression}")

    raise ConnectionError("模拟持续性网络错误")
