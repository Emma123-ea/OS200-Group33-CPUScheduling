"""Module 3: MLFQ and context-switch cost
Owner: Emmanuel Amponsah (Emma123-ea)

MLFQ: 3 queues. Q0 RR quantum params["quantum"], Q1 RR quantum
2 x that, Q2 FCFS. A process that uses its whole quantum drops one level.
A process in a lower queue is preempted when a higher queue gets work;
it goes to the back of its own queue without dropping.

Context-switch cost: add a Slice(CS, start, end) of length
params["context_switch"] each time the CPU changes from one process to a
different process. build_result already excludes CS time from CPU
utilisation, so the comparison table will show the cost automatically.
"""
from collections import deque
from scheduler.models import CS, IDLE, Slice, build_result


def mlfq(processes, params):
    q = params["quantum"]
    quanta = [q, 2 * q, None]            # Q0, Q1, Q2 (None = FCFS, no limit)
    queues = [deque(), deque(), deque()]
    remaining = {p.pid: p.burst for p in processes}
    level = {p.pid: 0 for p in processes}
    arrivals = sorted(processes, key=lambda p: p.arrival)
    next_arrival = 0
    time = 0
    finished = 0
    current = None    # pid running now
    used = 0          # units it has used of its current quantum
    timeline = []

    def admit(now):
        """Move every process that has arrived by `now` into Q0."""
        nonlocal next_arrival
        while next_arrival < len(arrivals) and arrivals[next_arrival].arrival <= now:
            queues[0].append(arrivals[next_arrival].pid)
            next_arrival += 1

    def record(pid, start):
        """Add one time unit to the Gantt chart, joining it to the
        previous block if the same process is still running."""
        if timeline and timeline[-1].pid == pid and timeline[-1].end == start:
            timeline[-1] = Slice(pid, timeline[-1].start, start + 1)
        else:
            timeline.append(Slice(pid, start, start + 1))

    raise NotImplementedError    # remove when the function is finished


def add_context_switches(timeline, cost):
    """Return a new timeline with a CS slice inserted between different
    processes, shifting later slices to the right. Can be reused by
    other modules to show how switch cost affects them."""
    # TODO
    raise NotImplementedError


ALGORITHMS = {"MLFQ": mlfq}