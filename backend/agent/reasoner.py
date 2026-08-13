from llm import chat_with_ai
from tools.schema import tools


class Reasoner:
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

        return chat_with_ai(messages, tools)
