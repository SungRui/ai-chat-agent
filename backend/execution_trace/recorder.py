from datetime import datetime, timezone
from typing import Any
import uuid

from execution_trace.event import TraceEvent


class TraceRecorder:

    def __init__(
        self,
        run_id: str,
        session_id: str | None = None,
        repository=None,
    ):
        self.run_id = run_id
        self.session_id = session_id
        self.repository = repository
        self.events: list[TraceEvent] = []

    def start_run(self):

        if not self.repository:
            return

        if not self.session_id:
            raise ValueError("session_id is required when using TraceRepository")

        self.repository.create_run(
            run_id=self.run_id,
            session_id=self.session_id,
            status="running",
            started_at=datetime.now(timezone.utc).isoformat(),
        )

    def record(
        self,
        event_type: str,
        data: dict[str, Any] | None = None,
    ) -> TraceEvent:

        event = TraceEvent(
            event_id=str(uuid.uuid4()),
            run_id=self.run_id,
            event_type=event_type,
            timestamp=datetime.now(timezone.utc).isoformat(),
            data=data or {},
        )

        self.events.append(event)

        if self.repository:
            self.repository.add_event(event)

        return event

    def finish_run(
        self,
        status: str,
    ):

        if not self.repository:
            return

        self.repository.finish_run(
            run_id=self.run_id,
            status=status,
            finished_at=datetime.now(timezone.utc).isoformat(),
        )

    def get_events(self) -> list[TraceEvent]:
        return self.events
