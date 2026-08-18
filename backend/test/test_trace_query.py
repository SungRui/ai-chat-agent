from execution_trace.repository import TraceRepository

repository = TraceRepository()

run_id = "8bd34685-0783-4e9d-88cd-bceb05fdeb83"

trace = repository.get_trace(run_id)

print("Run:")
print(trace["run"])

print()

print("Event count:")
print(len(trace["events"]))

print()

print("Event types:")

for event in trace["events"]:
    print(event.event_type)
