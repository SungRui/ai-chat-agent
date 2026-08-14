import time
from llm import chat_with_ai
from tools.schema import tools
from agent.retry import RetryPolicy


class Reasoner:
    def __init__(self):
        self.max_retries = 3

    def think(self, messages):
        """
        根据当前上下文，让LLM决定下一步动作。

        输入:
            messages

        输出:
            LLM response

        response可能包含:

        1. tool_calls
            表示需要调用工具

        2. content
            表示直接回答
        """

        last_error = None

        for attempt in range(self.max_retries):
            try:
                response = chat_with_ai(messages, tools)

                return response

            except Exception as e:
                last_error = e

                if not RetryPolicy.should_retry(e):
                    raise e
                
                print(f"LLM调用失败，第{attempt+1}次重试")
                delay = 2**attempt
                print(f"等待 {delay} 秒后重试")
                time.sleep(delay)

        raise last_error
