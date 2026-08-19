import time
from llm import chat_with_ai
from agent.retry import RetryPolicy


class Reasoner:

    def __init__(self, max_attempts=3):
        # 总尝试次数（包含第一次调用）
        self.max_attempts = max_attempts

    def think(self, messages, tools=None):
        """
        根据当前上下文，让LLM决定下一步动作。

        输入:
            messages:
                当前 Agent 对话上下文
            tools:
                本次 Agent Run 选择出的 Tool Schema。
                如果为 None，则不提供 Tool。

        输出:
            LLM response

        response可能包含:

        1. tool_calls
            表示需要调用工具

        2. content
            表示直接回答
        """

        last_error = None

        for attempt in range(self.max_attempts):
            try:
                response = chat_with_ai(messages, tools=tools)

                return response

            except Exception as e:
                last_error = e

                if not RetryPolicy.should_retry(e):
                    raise
                delay = 2**attempt
                print(
                    f"[LLM Retry] "
                    f"attempt={attempt + 1}/{self.max_attempts}, "
                    f"error={type(e).__name__}, "
                    f"sleep={delay}s"
                )
                time.sleep(delay)

        raise last_error
