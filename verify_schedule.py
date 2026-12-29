"""Run python verify_schedule.py from any directory with Python 3.9+."""
import csv
from pathlib import Path

with Path(__file__).with_name("Schedule.csv").open(encoding="utf-8-sig") as source:
    tasks = {row["ID"]: row for row in csv.DictReader(source)}

# The CSV lists predecessors before their successors.
parents = {key: row["Predecessors"].split() for key, row in tasks.items()}
finish = {}
duration = {}
for key, row in tasks.items():
    duration[key] = sum(float(row[col]) for col in ("Low", "Mode", "High")) / 3
    start = max((finish[p] for p in parents[key]), default=0)
    finish[key] = start + duration[key]
    assert [duration[key], start, finish[key]] == [
        float(row[col]) for col in ("Weeks", "ES", "EF")
    ], key

end = max(finish.values())
latest = {}
critical = []
for key in reversed(tasks):
    successors = [k for k in tasks if key in parents[k]]
    limit = min((latest[k] for k in successors), default=end)
    latest[key] = limit - duration[key]
    slack = limit - finish[key]
    assert [latest[key], limit, slack] == [
        float(tasks[key][col]) for col in ("LS", "LF", "Float")
    ], key
    if slack == 0:
        critical.append(key)

assert len(tasks) == 20 and end == 39 and len(critical) == 14
print(f"{end:g} weeks | Critical activities in schedule order", *reversed(critical))
