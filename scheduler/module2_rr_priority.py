"""Module 2: Round Robin and Priority with aging
Owner:Larbi Daniel Dwamena  (Daniel gif4)

Use params["quantum"] for Round Robin and params["aging"] for Priority
(every `aging` time units a waiting process gains 1 priority level;
0 means no aging). Lower priority number = higher priority.
"""
from scheduler.models import IDLE, Slice, build_result


def round_robin(processes, params):
    # TODO: ready queue, run each for up to params["quantum"].
    # Class convention: a process arriving at the same moment another is
    # preempted joins the queue BEFORE the preempted one. Confirm with your notes.
    raise NotImplementedError


def priority_aging(processes, params):
    # TODO: preemptive priority, waiting processes improve every params["aging"] units
    raise NotImplementedError


ALGORITHMS = {"RR": round_robin, "Priority+Aging": priority_aging}
