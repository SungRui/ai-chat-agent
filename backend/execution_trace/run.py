from dataclasses import dataclass


@dataclass
class RunRecord:
    run_id: str
    session_id: str
    status: str
    started_at: str
    finished_at: str | None = None
