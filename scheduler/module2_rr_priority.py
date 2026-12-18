"""Module 2: Round Robin and Priority with aging
Owner: Larbi Daniel Dwamena (Daniel-gif4)
"""
from collections import deque
from scheduler.models import IDLE, Slice, build_result


def round_robin(processes, params):
    q = params["quantum"]
    arrivals = sorted(processes, key=lambda p: p.arrival)
    remaining = {p.pid: p.burst for p in processes}
    queue = deque()
    next_arrival = 0
    time = 0
    timeline = []

    def admit(now):
        """Add every process that has arrived by `now` to the back of the queue."""
        nonlocal next_arrival
        while next_arrival < len(arrivals) and arrivals[next_arrival].arrival <= now:
            queue.append(arrivals[next_arrival].pid)
            next_arrival += 1

    admit(time)
    while queue or next_arrival < len(arrivals):
        # Nothing ready: CPU is idle until the next process arrives.
        if not queue:
            next_time = arrivals[next_arrival].arrival
            timeline.append(Slice(IDLE, time, next_time))
            time = next_time
            admit(time)
            continue

        # Rule 1 and 2: take the first process, run up to one quantum.
        pid = queue.popleft()
        run = min(q, remaining[pid])
        timeline.append(Slice(pid, time, time + run))
        time += run
        remaining[pid] -= run

        # Rule 3: new arrivals join the queue first.
        admit(time)

        # Rule 4: unfinished process goes to the very back.
        if remaining[pid] > 0:
            queue.append(pid)

    return build_result("RR", processes, timeline)


def priority_aging(processes, params):
    """Non-preemptive priority scheduling with aging.

    Lower priority number = more important. Every `aging` time units a
    process has waited since it arrived, its effective priority improves by
    1 (so old, low-priority jobs cannot starve). aging = 0 turns aging off.
    Ties: earlier arrival, then CSV order.
    """
    aging = params.get("aging", 0)
    waiting = list(processes)    # not started yet, in CSV order
    order = {p.pid: i for i, p in enumerate(processes)}
    time = 0
    timeline = []

    def effective(p):
        boost = (time - p.arrival) // aging if aging > 0 else 0
        return p.priority - boost

    while waiting:
        ready = [p for p in waiting if p.arrival <= time]
        if not ready:
            next_time = min(p.arrival for p in waiting)
            timeline.append(Slice(IDLE, time, next_time))
            time = next_time
            continue

        p = min(ready, key=lambda p: (effective(p), p.arrival, order[p.pid]))
        timeline.append(Slice(p.pid, time, time + p.burst))
        time += p.burst
        waiting.remove(p)

    return build_result("Priority+Aging", processes, timeline)


ALGORITHMS = {"RR": round_robin, "Priority+Aging": priority_aging}