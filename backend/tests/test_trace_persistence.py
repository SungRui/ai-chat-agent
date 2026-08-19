import uuid

from execution_trace.recorder import TraceRecorder
from execution_trace.repository import TraceRepository

run_id = str(uuid.uuid4())

repository = TraceRepository()

recorder = TraceRecorder(
    run_id=run_id,
    session_id="trace-persistence-test",
    repository=repository,
)

# 1. 开始 Run
recorder.start_run()

# 2. 记录事件
recorder.record("run_started", {"message": "test run started"})

recorder.record(
    "llm_called",
    {
        "model": "deepseek-chat",
        "iteration": 1,
    },
)

recorder.record(
    "tool_executed",
    {
        "tool_name": "calculator",
        "success": True,
        "result": 56088,
    },
)

# 3. 完成 Run
recorder.finish_run("completed")

print("Trace persistence test completed")
print("run_id:", run_id)

print("\nIn-memory events:")

for event in recorder.get_events():
    print(event)
