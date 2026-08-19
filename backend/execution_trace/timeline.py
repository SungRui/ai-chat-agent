from execution_trace.event import TraceEvent


class TimelineBuilder:
    def build(self, events: list[TraceEvent]):
        timeline = []
        for index, event in enumerate(events, start=1):
            item = {
                "step": index,
                "event": event.event_type,
                "type": self.get_type(event.event_type),
                "description": self.describe(event),
                "data": event.data,
            }
            timeline.append(item)
        return timeline

    def get_type(self, event_type: str):

        mapping = {
            "run_started": "SYSTEM",
            "memory_loaded": "MEMORY",
            "llm_called": "LLM",
            "llm_response": "LLM",
            "tool_call_requested": "TOOL",
            "tool_executed": "TOOL",
            "tool_failed": "TOOL",
            "recovery_started": "RECOVERY",
            "recovery_action": "RECOVERY",
            "final_answer": "OUTPUT",
            "run_finished": "SYSTEM",
        }

        return mapping.get(
            event_type,
            "UNKNOWN",
        )

    def describe(
        self,
        event: TraceEvent,
    ):

        if event.event_type == "run_started":
            return "Agent run started"

        if event.event_type == "llm_called":
            iteration = event.data.get("iteration")
            return f"LLM reasoning started " f"(iteration {iteration})"

        if event.event_type == "llm_response":
            if event.data.get("has_tool_calls"):
                return "LLM decided to call tools"
            return "LLM generated final response"

        if event.event_type == "tool_call_requested":
            return f"Tool requested: " f"{event.data.get('tool_name')}"

        if event.event_type == "tool_executed":
            tool = event.data.get("tool_name")
            success = event.data.get("success")
            return f"Tool {tool} " f"execution " f"{'success' if success else 'failed'}"

        if event.event_type == "final_answer":
            return "Agent generated final answer"

        if event.event_type == "run_finished":
            return "Agent run finished"

        return event.event_type
