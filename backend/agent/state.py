from agent.agent_status import AgentStatus


class AgentState:

    def __init__(self, system_prompt=None, history=None):
        self.messages = []

        if system_prompt:
            self.messages.append(system_prompt)

        if history:
            self.messages.extend(history)

        # 工具执行历史
        self.tool_history = []
        # iteration
        self.iteration = 0
        self.max_iterations = 5
        # 状态
        self.status = AgentStatus.RUNNING
        # 最终回答
        self.answer = None
        # 错误信息
        self.error = None
        # 当前错误处理策略
        self.error_strategy = None
