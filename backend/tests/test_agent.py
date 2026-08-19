from types import SimpleNamespace


class MaxIterationTestReasoner:

    def think(self, messages):
        """
        测试专用 Reasoner。

        每次调用都返回一个 Tool Call，
        强制 Agent 持续进入下一轮。
        """

        return SimpleNamespace(
            content=None,
            tool_calls=[
                SimpleNamespace(
                    id="test_max_iteration_call",
                    function=SimpleNamespace(
                        name="loop_test",
                        arguments='{"expression": "123"}',
                    ),
                )
            ],
        )


from agent.agent import Agent

agent = Agent()


def run_test(test_name, session_id, message):
    print("\n" + "=" * 70)
    print(f"🧪 {test_name}")
    print(f"session_id: {session_id}")
    print(f"user: {message}")
    print("=" * 70)

    try:
        result = agent.run(session_id, message)

        print("\n--- Agent Result ---")
        print(result)

        return result

    except Exception as e:
        print("\n❌ Agent Exception")
        print(f"type: {type(e).__name__}")
        print(f"error: {e}")

        return None


def test_case_1():
    run_test("Case 1：正常 Tool Calling", "test_case_1", "现在几点了")


def test_case_2():
    run_test("Case 2-1：第一轮计算", "test_case_2", "帮我计算 123 * 456")

    run_test("Case 2-2：读取上一轮结果", "test_case_2", "把刚才的结果乘 2")


def test_case_3():
    run_test("Case 3：Tool 执行失败", "test_case_3", "帮我计算 100 + abc")


def test_case_4():
    run_test("Case 4：数学边界条件", "test_case_4", "帮我计算 100 / 0")


def test_case_5():
    session_id = "test_case_5"
    user_message = "请调用 recovery_test 工具，expression 参数使用 abc"

    print("\n" + "=" * 70)
    print("🧪 Case 5：LLM Fix Recovery")
    print(f"session_id: {session_id}")
    print(f"user: {user_message}")
    print("=" * 70)

    result = agent.run(session_id, user_message)

    print("\n--- Agent Result ---")
    print(result)


def test_case_6():
    session_id = "test_case_6"
    user_message = "请调用 retry_test 工具，expression 参数使用 123"

    print("\n" + "=" * 70)
    print("🧪 Case 6：Tool Retry")
    print(f"session_id: {session_id}")
    print(f"user: {user_message}")
    print("=" * 70)

    result = agent.run(session_id, user_message)

    print("\n--- Agent Result ---")
    print(result)


def test_case_7():
    session_id = "test_case_7"
    user_message = "请调用 retry_exhausted 工具，expression 参数使用 123"

    print("\n" + "=" * 70)
    print("🧪 Case 7：Retry Exhausted")
    print(f"session_id: {session_id}")
    print(f"user: {user_message}")
    print("=" * 70)

    result = agent.run(session_id, user_message)

    print("\n--- Agent Result ---")
    print(result)


def test_case_8():
    session_id = "test_case_8"

    print("\n" + "=" * 70)
    print("🧪 Case 8：Max Iterations")
    print(f"session_id: {session_id}")
    print("=" * 70)

    # 保存真实 Reasoner
    original_reasoner = agent.reasoner

    try:
        # 替换成测试 Reasoner
        agent.reasoner = MaxIterationTestReasoner()

        result = agent.run(session_id, "请测试最大执行轮数")

        print("\n--- Agent Result ---")
        print(result)

    finally:
        # 恢复真实 Reasoner
        agent.reasoner = original_reasoner


def test_case_9():
    session_id = "test_case_9"

    print("\n" + "=" * 70)
    print("🧪 Case 9：Unknown Error")
    print(f"session_id: {session_id}")
    print("=" * 70)

    result = agent.run(session_id, "请调用 unknown_error 工具，expression 参数使用 123")

    print("\n--- Agent Result ---")
    print(result)


def test_case_10():
    run_test(
        "Case 1：正常 Tool Calling",
        "test_case_10",
        """
        帮我解析下面的 JSON：
        {"name":"Alice","age":25}
        """,
    )
    # run_test(
    #     "Case 1：正常 Tool Calling",
    #     "test_case_10",
    #     """
    #     请从下面的 JSON 中读取 user.name：
    #     {"user":{"name":"Tom","age":30}}
    #     """,
    # )


def test_case_11():
    run_test(
        "Case Web Search",
        "test_case_web_search",
        "帮我搜索 Python FastAPI 是什么",
    )


def test_case_12():
    run_test(
        "Case File Reader",
        "test_case_file_reader",
        "请读取 sample.txt，并告诉我里面写了什么。",
    )


if __name__ == "__main__":
    # test_case_1()
    # test_case_2()
    # test_case_3()
    # test_case_4()
    # test_case_5()
    # test_case_6()
    # test_case_7()
    # test_case_8()
    # test_case_9()
    # test_case_10()
    # test_case_11()
    test_case_12()
