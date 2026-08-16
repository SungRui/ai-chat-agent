call_count = 0


def recovery_test(expression):
    """
    专门用于测试 Agent 的 llm_fix Recovery。

    第一次调用：
        故意抛出 NameError

    第二次及以后：
        正常返回
    """
    global call_count

    call_count += 1

    print(f"[recovery_test] call_count = {call_count}")
    print(f"[recovery_test] expression = {expression}")
    
    if call_count == 1:
        raise NameError("变量 abc 未定义")


    return f"Recovery 成功：{expression}"
