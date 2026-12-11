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
    # TODO: preemptive, check at every time unit for a shorter remaining time
    raise NotImplementedError


ALGORITHMS = {"FCFS": fcfs, "SJF": sjf, "SRTF": srtf}