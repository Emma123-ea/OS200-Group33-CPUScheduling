"""Module 3 tests: answers worked out by hand."""
from scheduler.models import IDLE, Process, Slice
from scheduler.module3_mlfq import mlfq


def test_mlfq_demotes_after_full_quantum():
    # q=2: A uses its full Q0 quantum (0-2) and drops to Q1.
    # B runs in Q0 (2-4), then A finishes in Q1 (4-7).
    procs = [Process("A", 0, 5), Process("B", 1, 2)]
    r = mlfq(procs, {"quantum": 2})
    assert r.timeline == [Slice("A", 0, 2), Slice("B", 2, 4), Slice("A", 4, 7)]
    assert r.waiting == {"A": 2, "B": 1}


def test_mlfq_quantum_one():
    # q=1: A 0-1 (to Q1), B 1-2 (to Q1), A 2-4 (to Q2), B 4-5 done, A 5-7 done.
    procs = [Process("A", 0, 5), Process("B", 1, 2)]
    r = mlfq(procs, {"quantum": 1})
    assert r.timeline == [Slice("A", 0, 1), Slice("B", 1, 2), Slice("A", 2, 4),
                          Slice("B", 4, 5), Slice("A", 5, 7)]
    assert r.avg_waiting == 2.0


def test_mlfq_new_arrival_preempts_lower_queue():
    # q=1: A drops to Q1 at time 1. B arrives at 2 in Q0 and takes the CPU
    # straight away, even though A is part way through its Q1 quantum.
    procs = [Process("A", 0, 6), Process("B", 2, 1)]
    r = mlfq(procs, {"quantum": 1})
    assert r.timeline == [Slice("A", 0, 2), Slice("B", 2, 3), Slice("A", 3, 7)]
    assert r.waiting == {"A": 1, "B": 0}


def test_mlfq_idle_gap():
    procs = [Process("A", 0, 1), Process("B", 4, 1)]
    r = mlfq(procs, {"quantum": 2})
    assert r.timeline == [Slice("A", 0, 1), Slice(IDLE, 1, 4), Slice("B", 4, 5)]



def test_context_switch_inserted_between_different_processes():
    from scheduler.models import CS
    from scheduler.module3_mlfq import add_context_switches
    timeline = [Slice("A", 0, 2), Slice("B", 2, 4), Slice("A", 4, 7)]
    assert add_context_switches(timeline, 1) == [
        Slice("A", 0, 2), Slice(CS, 2, 3), Slice("B", 3, 5),
        Slice(CS, 5, 6), Slice("A", 6, 9)]


def test_no_switch_cost_when_zero_or_same_process():
    from scheduler.module3_mlfq import add_context_switches
    timeline = [Slice("A", 0, 2), Slice(IDLE, 2, 4), Slice("B", 4, 5)]
    assert add_context_switches(timeline, 0) == timeline
    assert add_context_switches([Slice("A", 0, 3)], 2) == [Slice("A", 0, 3)]