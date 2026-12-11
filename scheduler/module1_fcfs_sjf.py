"""Module 1: FCFS and SJF / SRTF
Owner: <full name> (<GitHub username>)

Each function takes the process list and a params dict, and returns
build_result(name, processes, timeline). See models.py for the contract.

Tie-break rule the whole group uses: if two processes are equal,
the one that arrived first wins, then the one listed first in the CSV.
Add an IDLE slice whenever the CPU has nothing ready.
"""
from scheduler.models import IDLE, Slice, build_result


def fcfs(processes, params):
    # TODO: run processes in arrival order, no preemption
    raise NotImplementedError


def sjf(processes, params):
    # TODO: non-preemptive, pick the shortest burst among arrived processes
    raise NotImplementedError


def srtf(processes, params):
    # TODO: preemptive, check at every time unit for a shorter remaining time
    raise NotImplementedError


ALGORITHMS = {"FCFS": fcfs, "SJF": sjf, "SRTF": srtf}
