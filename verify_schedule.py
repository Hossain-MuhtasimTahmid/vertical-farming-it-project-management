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

# Resource demand per working week, before and after moving F.
def loading(resource, smooth=False):
    demand = [0] * int(end)
    for row in tasks.values():
        start = (int(row["Smoothed_start_week"]) - 1 if smooth else int(row["ES"]))
        for week in range(start, start + int(row["Weeks"])):
            demand[week] += int(row[resource])
    return demand


for resource in ("Engineers", "Technicians", "Kits"):
    early, revised = loading(resource), loading(resource, True)
    print(resource, "total", sum(early), "peak", max(early), "to", max(revised))
    assert sum(early) == sum(revised)
assert max(loading("Engineers")) == 9 and max(loading("Engineers", True)) == 7
assert max(loading("Technicians", True)) <= 6 and max(loading("Kits", True)) <= 3

# Cumulative reductions in weeks and incremental costs in thousands of yen.
budget = {k: int(row["Budget_JPY_000"]) for k, row in tasks.items()}
assert sum(budget.values()) == 16250
premium = dict(I=150, L=200, C=250, J=120, G=300)
for i, changes in enumerate(("", "I", "IL", "ILC", "ILCIJ", "ILCIJG", "ILCIJGG")):
    revised = {}
    for k in tasks:
        ready = max((revised[p] for p in parents[k]), default=0)
        revised[k] = ready + duration[k] - changes.count(k)
    total = sum(budget.values()) + sum(premium[k] for k in changes)
    assert revised["T"] == 39 - i
    assert total == [16250, 16400, 16600, 16850, 17120, 17420, 17720][i]
    print(changes or "Baseline", revised["T"], "weeks", total, "JPY thousands")

done = sum(budget[k] for k in "ABCDEFGHJK")
pv, ev, ac = [done + fraction * budget["I"] for fraction in (.75, .50, .80)]
assert (pv, ev, ac) == (12100, 11850, 12150)
print(f"CPI {ev/ac:.4f} | SPI {ev/pv:.4f} | CSI {ev/ac*ev/pv:.4f}")
