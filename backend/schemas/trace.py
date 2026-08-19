from pydantic import BaseModel
from typing import Any


class RunResponse(BaseModel):

    run_id: str
    session_id: str
    status: str
    started_at: str
    finished_at: str | None


class TraceEventResponse(BaseModel):

    event_id: str
    run_id: str
    event_type: str
    timestamp: str
    data: dict[str, Any]


class TraceResponse(BaseModel):

    run: RunResponse
    events: list[TraceEventResponse]


class TimelineItemResponse(BaseModel):

    step: int
    event: str
    type: str
    description: str
    data: dict[str, Any]


class TimelineResponse(BaseModel):

    run_id: str
    timeline: list[TimelineItemResponse]
