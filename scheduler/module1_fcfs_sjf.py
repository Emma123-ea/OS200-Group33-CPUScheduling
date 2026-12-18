"""Module 1: FCFS and SJF / SRTF
Owner: Frank Adu (adufrank-alt)

Each function takes the process list and a params dict, and returns
build_result(name, processes, timeline). See models.py for the contract.

Tie-break rule the whole group uses: if two processes are equal,
the one that arrived first wins, then the one listed first in the CSV.
Add an IDLE slice whenever the CPU has nothing ready.
"""
from scheduler.models import IDLE, Slice, build_result


def fcfs(processes, params):
    queue = sorted(processes, key=lambda p: p.arrival)
    time = 0
    timeline = []

    for p in queue:
        if time < p.arrival:
            timeline.append(Slice(IDLE, time, p.arrival))
            time = p.arrival
        timeline.append(Slice(p.pid, time, time + p.burst))
        time += p.burst

    return build_result("FCFS", processes, timeline)


def sjf(processes, params):
    waiting = list(processes)    # not started yet, in CSV order
    time = 0
    timeline = []

    while waiting:
        ready = [p for p in waiting if p.arrival <= time]
        if not ready:
            next_time = min(p.arrival for p in waiting)
            timeline.append(Slice(IDLE, time, next_time))
            time = next_time
            continue

        p = min(ready, key=lambda p: (p.burst, p.arrival))
        timeline.append(Slice(p.pid, time, time + p.burst))
        time += p.burst
        waiting.remove(p)

    return build_result("SJF", processes, timeline)


def srtf(processes, params):
    """Preemptive SJF: at every time unit run the ready process with the
    least remaining time. Ties: earlier arrival, then CSV order."""
    remaining = {p.pid: p.burst for p in processes}
    order = {p.pid: i for i, p in enumerate(processes)}
    time = 0
    timeline = []

    def add(pid, start, end):
        # merge with the previous slice if the same process keeps running
        if timeline and timeline[-1].pid == pid and timeline[-1].end == start:
            timeline[-1] = Slice(pid, timeline[-1].start, end)
        else:
            timeline.append(Slice(pid, start, end))

    while any(remaining.values()):
        ready = [p for p in processes
                 if p.arrival <= time and remaining[p.pid] > 0]
        if not ready:
            next_time = min(p.arrival for p in processes if remaining[p.pid] > 0)
            add(IDLE, time, next_time)
            time = next_time
            continue

        p = min(ready, key=lambda p: (remaining[p.pid], p.arrival, order[p.pid]))
        add(p.pid, time, time + 1)
        remaining[p.pid] -= 1
        time += 1

    return build_result("SRTF", processes, timeline)


ALGORITHMS = {"FCFS": fcfs, "SJF": sjf, "SRTF": srtf}