"""Module 3: MLFQ and context-switch cost
Owner: <full name> (<GitHub username>)

MLFQ suggestion: 3 queues. Q0 RR quantum params["quantum"], Q1 RR quantum
2 x that, Q2 FCFS. A process that uses its whole quantum drops one level.

Context-switch cost: add a Slice(CS, start, end) of length
params["context_switch"] each time the CPU changes from one process to a
different process. build_result already excludes CS time from CPU
utilisation, so the comparison table will show the cost automatically.
"""
from scheduler.models import CS, IDLE, Slice, build_result


def mlfq(processes, params):
    # TODO
    raise NotImplementedError


def add_context_switches(timeline, cost):
    """Return a new timeline with a CS slice inserted between different
    processes, shifting later slices to the right. Can be reused by
    other modules to show how switch cost affects them."""
    # TODO
    raise NotImplementedError


ALGORITHMS = {"MLFQ": mlfq}
