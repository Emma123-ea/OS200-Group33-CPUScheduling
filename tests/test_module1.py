"""Module 1 tests: answers worked out by hand."""
from scheduler.models import IDLE, Process, Slice
from scheduler.module1_fcfs_sjf import fcfs


def test_fcfs_basic_example():
    procs = [Process("P1", 0, 5), Process("P2", 1, 3),
             Process("P3", 2, 8), Process("P4", 3, 6)]
    r = fcfs(procs, {})
    assert r.timeline == [Slice("P1", 0, 5), Slice("P2", 5, 8),
                          Slice("P3", 8, 16), Slice("P4", 16, 22)]
    assert r.waiting == {"P1": 0, "P2": 4, "P3": 6, "P4": 13}
    assert r.avg_waiting == 5.75
    assert r.avg_turnaround == 11.25


def test_fcfs_idle_gap():
    procs = [Process("P1", 0, 2), Process("P2", 5, 3)]
    r = fcfs(procs, {})
    assert r.timeline == [Slice("P1", 0, 2), Slice(IDLE, 2, 5), Slice("P2", 5, 8)]
    assert r.waiting == {"P1": 0, "P2": 0}