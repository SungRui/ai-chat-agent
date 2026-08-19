from schemas.trace import (
    RunResponse,
    TraceEventResponse,
    TraceResponse,
)


def test_schema():

    run = RunResponse(
        run_id="test-run",
        session_id="test-session",
        status="completed",
        started_at="2026-08-17",
        finished_at="2026-08-17",
    )

    event = TraceEventResponse(
        event_id="event-001",
        run_id="test-run",
        event_type="llm_called",
        timestamp="2026-08-17",
        data={"model": "deepseek-chat"},
    )

    trace = TraceResponse(run=run, events=[event])

    print(trace.model_dump())


if __name__ == "__main__":
    test_schema()
