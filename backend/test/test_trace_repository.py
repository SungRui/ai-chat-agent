import uuid
from datetime import datetime, timezone

from execution_trace.event import TraceEvent
from execution_trace.repository import TraceRepository

def now():
    return datetime.now(timezone.utc).isoformat()


run_id = str(uuid.uuid4())

repository = TraceRepository()

# 1. 创建 Run
repository.create_run(
    run_id=run_id,
    session_id="repository-test",
    status="running",
    started_at=now(),
)

# 2. 创建 Trace Event
event = TraceEvent(
    event_id=str(uuid.uuid4()),
    run_id=run_id,
    event_type="test_event",
    timestamp=now(),
    data={
        "message": "hello trace",
        "value": 123,
    },
)

repository.add_event(event)

# 3. 完成 Run
repository.finish_run(
    run_id=run_id,
    status="completed",
    finished_at=now(),
)

print("Repository test completed")
print("run_id:", run_id)
