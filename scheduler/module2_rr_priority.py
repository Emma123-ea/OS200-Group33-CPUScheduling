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


def priority_aging(processes, params):
    # TODO: preemptive priority, waiting processes improve every params["aging"] units
    raise NotImplementedError


ALGORITHMS = {"RR": round_robin, "Priority+Aging": priority_aging}