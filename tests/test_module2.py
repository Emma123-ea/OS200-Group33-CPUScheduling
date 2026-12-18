"""Module 2 tests: answers worked out by hand."""
from scheduler.models import IDLE, Process, Slice
from scheduler.module2_rr_priority import round_robin, priority_aging


def test_rr_basic_example_quantum_2():
    procs = [Process("P1", 0, 5), Process("P2", 1, 3),
             Process("P3", 2, 8), Process("P4", 3, 6)]
    r = round_robin(procs, {"quantum": 2})
    assert [(s.pid, s.start, s.end) for s in r.timeline] == [
        ("P1", 0, 2), ("P2", 2, 4), ("P3", 4, 6), ("P1", 6, 8),
        ("P4", 8, 10), ("P2", 10, 11), ("P3", 11, 13), ("P1", 13, 14),
        ("P4", 14, 16), ("P3", 16, 18), ("P4", 18, 20), ("P3", 20, 22)]
    assert r.waiting == {"P1": 9, "P2": 7, "P3": 12, "P4": 11}
    assert r.avg_waiting == 9.75


def test_rr_new_arrival_goes_before_preempted_process():
    # A's quantum ends at 2, exactly when B arrives: B must run next.
    procs = [Process("A", 0, 4), Process("B", 2, 1)]
    r = round_robin(procs, {"quantum": 2})
    assert r.timeline == [Slice("A", 0, 2), Slice("B", 2, 3), Slice("A", 3, 5)]


def test_rr_idle_gap():
    procs = [Process("A", 0, 2), Process("B", 5, 1)]
    r = round_robin(procs, {"quantum": 2})
    assert r.timeline == [Slice("A", 0, 2), Slice(IDLE, 2, 5), Slice("B", 5, 6)]


def test_priority_without_aging_picks_best_priority():
    procs = [Process("A", 0, 4, 1), Process("L", 1, 2, 3), Process("H", 3, 2, 1)]
    r = priority_aging(procs, {"aging": 0})
    assert r.timeline == [Slice("A", 0, 4), Slice("H", 4, 6), Slice("L", 6, 8)]


def test_priority_aging_lets_old_process_win():
    # at t=4: L waited 3 -> priority 3-3=0, H waited 1 -> 1-1=0, tie goes to
    # the earlier arrival (L)
    procs = [Process("A", 0, 4, 1), Process("L", 1, 2, 3), Process("H", 3, 2, 1)]
    r = priority_aging(procs, {"aging": 1})
    assert r.timeline == [Slice("A", 0, 4), Slice("L", 4, 6), Slice("H", 6, 8)]
    assert r.waiting == {"A": 0, "L": 3, "H": 3}


def test_priority_idle_gap_and_equal_priority_tie():
    procs = [Process("A", 0, 1, 2), Process("B", 3, 2, 2), Process("C", 3, 1, 2)]
    r = priority_aging(procs, {"aging": 0})
    assert r.timeline == [Slice("A", 0, 1), Slice(IDLE, 1, 3),
                          Slice("B", 3, 5), Slice("C", 5, 6)]