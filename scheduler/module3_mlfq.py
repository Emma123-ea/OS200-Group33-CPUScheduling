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

    admit(time)
    while finished < len(processes):
        # 1. Preempt: a higher queue has work, so the running process
        #    goes to the back of its own queue (no demotion).
        if current is not None and any(queues[i] for i in range(level[current])):
            queues[level[current]].append(current)
            current = None

        # 2. Pick: take the front process of the highest non-empty queue.
        if current is None:
            for i in range(3):
                if queues[i]:
                    current = queues[i].popleft()
                    used = 0
                    break

        # 3. Idle: nothing is ready, so the CPU waits one unit.
        if current is None:
            record(IDLE, time)
            time += 1
            admit(time)
            continue

        # 4. Run the chosen process for one time unit.
        record(current, time)
        time += 1
        remaining[current] -= 1
        used += 1
        admit(time)    # new arrivals join before a demoted process

        # 5. Finished, or used the whole quantum (drop one level).
        lvl = level[current]
        if remaining[current] == 0:
            finished += 1
            current = None
        elif quanta[lvl] is not None and used == quanta[lvl]:
            level[current] = min(lvl + 1, 2)
            queues[level[current]].append(current)
            current = None

    return build_result("MLFQ", processes, timeline)


def add_context_switches(timeline, cost):
    """Return a new timeline with a CS slice inserted between different
    processes, shifting later slices to the right. Can be reused by
    other modules to show how switch cost affects them."""
    # TODO
    raise NotImplementedError


ALGORITHMS = {"MLFQ": mlfq}