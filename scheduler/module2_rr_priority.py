"""Module 2: Round Robin and Priority with aging
Owner: Larbi Daniel Dwamena (Daniel-gif4)

Use params["quantum"] for Round Robin and params["aging"] for Priority
(every `aging` time units a waiting process gains 1 priority level;
0 means no aging). Lower priority number = higher priority.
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


def priority_aging(procs, params):
    aging = params.get("aging", 0)          # 0 = aging off
    order = {p.pid: i for i, p in enumerate(procs)}   # CSV order
    remaining = {p.pid: p.burst for p in procs}
    eff_prio = {p.pid: p.priority for p in procs}
    waited = {p.pid: 0 for p in procs}
    finish = {}
    ticks = []
    t = 0

    while any(r > 0 for r in remaining.values()):
        ready = [p for p in procs
                 if p.arrival <= t and remaining[p.pid] > 0]
        if not ready:
            ticks.append(IDLE)
            t += 1
            continue

        best = min(ready, key=lambda p: (eff_prio[p.pid],
                                         p.arrival,
                                         order[p.pid]))
        ticks.append(best.pid)
        remaining[best.pid] -= 1
        waited[best.pid] = 0
        t += 1
        if remaining[best.pid] == 0:
            finish[best.pid] = t

        if aging:
            for p in ready:
                if p.pid != best.pid:
                    waited[p.pid] += 1
                    if waited[p.pid] == aging:
                        eff_prio[p.pid] -= 1
                        waited[p.pid] = 0

    timeline = []
    start = 0
    for i in range(1, len(ticks) + 1):
        if i == len(ticks) or ticks[i] != ticks[start]:
            timeline.append(Slice(ticks[start], start, i))
            start = i

    return build_result("Priority", procs, timeline)
