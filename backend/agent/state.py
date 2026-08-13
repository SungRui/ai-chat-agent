class AgentState:

    def __init__(self, system_prompt=None, history=None):
        self.messages = []

        if system_prompt:
            self.messages.append(system_prompt)

        if history:
            self.messages.extend(history)

        self.tool_history = []
        self.iteration = 0
        self.max_iterations = 5
        self.status = "running"
        self.answer = None
