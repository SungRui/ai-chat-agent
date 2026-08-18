from fastapi import APIRouter, HTTPException
from execution_trace.repository import TraceRepository
from execution_trace.timeline import TimelineBuilder
from schemas.trace import (
    TraceResponse,
    RunResponse,
    TraceEventResponse,
    TimelineResponse,
    TimelineItemResponse,
)

router = APIRouter(
    prefix="/api/traces",
    tags=["Trace"],
)
repository = TraceRepository()


@router.get("/{run_id}", response_model=TraceResponse)
async def get_trace(run_id: str):
    trace_data = repository.get_trace(run_id)
    if not trace_data:
        raise HTTPException(status_code=404, detail="Trace not found")

    return TraceResponse(
        run=RunResponse(
            run_id=trace_data["run"].run_id,
            session_id=trace_data["run"].session_id,
            status=trace_data["run"].status,
            started_at=trace_data["run"].started_at,
            finished_at=trace_data["run"].finished_at,
        ),
        events=[
            TraceEventResponse(
                event_id=event.event_id,
                run_id=event.run_id,
                event_type=event.event_type,
                timestamp=event.timestamp,
                data=event.data,
            )
            for event in trace_data["events"]
        ],
    )


@router.get(
    "/{run_id}/timeline",
    response_model=TimelineResponse,
)
def get_trace_timeline(run_id: str):

    events = repository.get_events(run_id)

    if not events:
        raise HTTPException(
            status_code=404,
            detail="Trace not found",
        )

    builder = TimelineBuilder()

    timeline = builder.build(events)

    return TimelineResponse(
        run_id=run_id,
        timeline=[TimelineItemResponse(**item) for item in timeline],
    )
