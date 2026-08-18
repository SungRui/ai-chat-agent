from dataclasses import dataclass, field
from typing import Any


@dataclass
class TraceEvent:
    event_id: str
    run_id: str
    event_type: str
    timestamp: str
    data: dict[str, Any] = field(default_factory=dict)
