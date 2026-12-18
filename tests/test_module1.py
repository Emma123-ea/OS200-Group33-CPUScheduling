"""Module 1 tests: answers worked out by hand."""
from scheduler.models import IDLE, Process, Slice
from scheduler.module1_fcfs_sjf import fcfs, sjf, srtf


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


def test_sjf_basic_example():
    procs = [Process("P1", 0, 5), Process("P2", 1, 3),
             Process("P3", 2, 8), Process("P4", 3, 6)]
    r = sjf(procs, {})
    assert r.timeline == [Slice("P1", 0, 5), Slice("P2", 5, 8),
                          Slice("P4", 8, 14), Slice("P3", 14, 22)]
    assert r.waiting == {"P1": 0, "P2": 4, "P3": 12, "P4": 5}
    assert r.avg_waiting == 5.25


def test_sjf_tie_goes_to_earlier_arrival():
    procs = [Process("A", 0, 4), Process("B", 1, 2), Process("C", 2, 2)]
    r = sjf(procs, {})
    assert r.timeline == [Slice("A", 0, 4), Slice("B", 4, 6), Slice("C", 6, 8)]


def test_sjf_idle_gap():
    procs = [Process("A", 0, 1), Process("B", 3, 2)]
    r = sjf(procs, {})
    assert r.timeline == [Slice("A", 0, 1), Slice(IDLE, 1, 3), Slice("B", 3, 5)]


def test_srtf_basic_example():
    procs = [Process("P1", 0, 5), Process("P2", 1, 3),
             Process("P3", 2, 8), Process("P4", 3, 6)]
    r = srtf(procs, {})
    assert r.timeline == [Slice("P1", 0, 1), Slice("P2", 1, 4),
                          Slice("P1", 4, 8), Slice("P4", 8, 14),
                          Slice("P3", 14, 22)]
    assert r.waiting == {"P1": 3, "P2": 0, "P3": 12, "P4": 5}
    assert r.avg_waiting == 5.0


def test_srtf_idle_gap():
    procs = [Process("A", 0, 1), Process("B", 3, 2)]
    r = srtf(procs, {})
    assert r.timeline == [Slice("A", 0, 1), Slice(IDLE, 1, 3), Slice("B", 3, 5)]


def test_srtf_tie_keeps_running_process():
    procs = [Process("A", 0, 3), Process("B", 1, 2)]
    r = srtf(procs, {})
    # at t=1 A has 2 left, B has 2: tie goes to earlier arrival (A)
    assert r.timeline == [Slice("A", 0, 3), Slice("B", 3, 5)]