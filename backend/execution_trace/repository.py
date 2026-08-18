import json

from database.db import get_connection
from execution_trace.event import TraceEvent
from execution_trace.run import RunRecord


class TraceRepository:

    def __init__(self):
        self.conn = get_connection()

    def create_run(self, run_id, session_id, status, started_at):
        cursor = self.conn.cursor()

        cursor.execute(
            """
            INSERT INTO agent_runs(
                run_id,
                session_id,
                status,
                started_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (run_id, session_id, status, started_at),
        )

        self.conn.commit()

    def add_event(self, event):

        cursor = self.conn.cursor()

        cursor.execute(
            """
            INSERT INTO agent_trace_events(
                event_id,
                run_id,
                event_type,
                timestamp,
                data
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                event.event_id,
                event.run_id,
                event.event_type,
                event.timestamp,
                json.dumps(event.data, ensure_ascii=False),
            ),
        )

        self.conn.commit()

    def finish_run(self, run_id, status, finished_at):

        cursor = self.conn.cursor()

        cursor.execute(
            """
            UPDATE agent_runs
            SET status = ?,
                finished_at = ?
            WHERE run_id = ?
            """,
            (status, finished_at, run_id),
        )

        self.conn.commit()

    def get_run(self, run_id: str) -> RunRecord | None:

        cursor = self.conn.cursor()

        cursor.execute(
            """
        SELECT
            run_id,
            session_id,
            status,
            started_at,
            finished_at
        FROM agent_runs
        WHERE run_id = ?
        """,
            (run_id,),
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return RunRecord(
            run_id=row[0],
            session_id=row[1],
            status=row[2],
            started_at=row[3],
            finished_at=row[4],
        )

    def get_events(self, run_id: str) -> list[TraceEvent]:

        cursor = self.conn.cursor()

        cursor.execute(
            """
        SELECT
            event_id,
            run_id,
            event_type,
            timestamp,
            data
        FROM agent_trace_events
        WHERE run_id = ?
        ORDER BY timestamp ASC
        """,
            (run_id,),
        )

        rows = cursor.fetchall()

        events = []

        for row in rows:

            data = json.loads(row[4]) if row[4] else {}

            events.append(
                TraceEvent(
                    event_id=row[0],
                    run_id=row[1],
                    event_type=row[2],
                    timestamp=row[3],
                    data=data,
                )
            )

        return events

    def get_trace(self, run_id: str):

        run = self.get_run(run_id)

        if run is None:
            return None

        events = self.get_events(run_id)

        return {
            "run": run,
            "events": events,
        }
