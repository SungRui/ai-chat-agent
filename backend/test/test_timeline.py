from execution_trace.repository import TraceRepository
from execution_trace.timeline import TimelineBuilder

run_id = "8bd34685-0783-4e9d-88cd-bceb05fdeb83"


repo = TraceRepository()

events = repo.get_events(run_id)


builder = TimelineBuilder()

timeline = builder.build(events)


for item in timeline:
    print(item)
