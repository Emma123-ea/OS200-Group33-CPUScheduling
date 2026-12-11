"""Shared data model. Every algorithm uses these, so do not change them
without telling the whole group.

Contract for every algorithm:
    def my_algorithm(processes: list[Process], params: dict) -> Result

    - processes: the list from loader.load_processes (do not modify it, copy if needed)
    - params: {"quantum": int, "context_switch": int, "aging": int}
    - build a timeline (list of Slice) and return build_result(name, processes, timeline)
"""
from dataclasses import dataclass, field

IDLE = "IDLE"   # CPU has nothing to run
CS = "CS"       # context switch overhead


@dataclass(frozen=True)
class Process:
    pid: str
    arrival: int
    burst: int
    priority: int = 0   # lower number = higher priority


@dataclass(frozen=True)
class Slice:
    """One block on the Gantt chart: pid ran from start to end."""
    pid: str
    start: int
    end: int


@dataclass
class Result:
    algorithm: str
    timeline: list
    completion: dict = field(default_factory=dict)
    turnaround: dict = field(default_factory=dict)
    waiting: dict = field(default_factory=dict)
    response: dict = field(default_factory=dict)

    @staticmethod
    def _avg(values: dict) -> float:
        return sum(values.values()) / len(values) if values else 0.0

    @property
    def avg_waiting(self) -> float:
        return self._avg(self.waiting)

    @property
    def avg_turnaround(self) -> float:
        return self._avg(self.turnaround)

    @property
    def avg_response(self) -> float:
        return self._avg(self.response)

    @property
    def total_time(self) -> int:
        return self.timeline[-1].end if self.timeline else 0

    @property
    def cpu_utilisation(self) -> float:
        busy = sum(s.end - s.start for s in self.timeline if s.pid not in (IDLE, CS))
        return 100.0 * busy / self.total_time if self.total_time else 0.0


def build_result(algorithm: str, processes: list, timeline: list) -> Result:
    """Work out all metrics from a finished timeline.

    Also checks the timeline is valid, so a bug in an algorithm fails loudly
    instead of producing wrong numbers.
    """
    ran = {p.pid: 0 for p in processes}
    first_start = {}
    completion = {}
    previous_end = 0

    for s in timeline:
        if s.end <= s.start:
            raise ValueError(f"{algorithm}: empty or backwards slice {s}")
        if s.start < previous_end:
            raise ValueError(f"{algorithm}: slice {s} overlaps the previous one")
        previous_end = s.end
        if s.pid in (IDLE, CS):
            continue
        if s.pid not in ran:
            raise ValueError(f"{algorithm}: unknown pid {s.pid}")
        ran[s.pid] += s.end - s.start
        first_start.setdefault(s.pid, s.start)
        completion[s.pid] = s.end

    by_pid = {p.pid: p for p in processes}
    for pid, total in ran.items():
        p = by_pid[pid]
        if total != p.burst:
            raise ValueError(f"{algorithm}: {pid} ran {total} units but burst is {p.burst}")
        if first_start[pid] < p.arrival:
            raise ValueError(f"{algorithm}: {pid} ran before it arrived")

    result = Result(algorithm, list(timeline), completion)
    for p in processes:
        result.turnaround[p.pid] = completion[p.pid] - p.arrival
        result.waiting[p.pid] = result.turnaround[p.pid] - p.burst
        result.response[p.pid] = first_start[p.pid] - p.arrival
    return result
