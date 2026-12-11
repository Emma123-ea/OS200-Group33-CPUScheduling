"""Tests for the shared code (models and loader)."""
import pytest

from scheduler.loader import load_processes
from scheduler.models import IDLE, Process, Slice, build_result


def test_metrics_from_hand_worked_fcfs():
    # P1(0,4) P2(1,3) P3(2,1) run FCFS: P1 0-4, P2 4-7, P3 7-8
    procs = [Process("P1", 0, 4), Process("P2", 1, 3), Process("P3", 2, 1)]
    timeline = [Slice("P1", 0, 4), Slice("P2", 4, 7), Slice("P3", 7, 8)]
    r = build_result("FCFS", procs, timeline)
    assert r.waiting == {"P1": 0, "P2": 3, "P3": 5}
    assert r.turnaround == {"P1": 4, "P2": 6, "P3": 6}
    assert r.avg_waiting == pytest.approx(8 / 3)
    assert r.cpu_utilisation == 100.0


def test_idle_time_lowers_utilisation():
    procs = [Process("P1", 2, 2)]
    r = build_result("X", procs, [Slice(IDLE, 0, 2), Slice("P1", 2, 4)])
    assert r.cpu_utilisation == 50.0
    assert r.waiting == {"P1": 0}


def test_wrong_burst_is_caught():
    with pytest.raises(ValueError, match="burst"):
        build_result("X", [Process("P1", 0, 3)], [Slice("P1", 0, 2)])


def test_running_before_arrival_is_caught():
    with pytest.raises(ValueError, match="before it arrived"):
        build_result("X", [Process("P1", 5, 2)], [Slice("P1", 0, 2)])


def test_overlap_is_caught():
    procs = [Process("P1", 0, 2), Process("P2", 0, 2)]
    with pytest.raises(ValueError, match="overlaps"):
        build_result("X", procs, [Slice("P1", 0, 2), Slice("P2", 1, 3)])


def test_loader_reads_sample_file():
    procs = load_processes("data/basic.csv")
    assert [p.pid for p in procs] == ["P1", "P2", "P3", "P4"]
    assert procs[1] == Process("P2", 1, 3, 1)


def test_loader_priority_is_optional(tmp_path):
    f = tmp_path / "p.csv"
    f.write_text("pid,arrival,burst\nA,0,2\n")
    assert load_processes(f) == [Process("A", 0, 2, 0)]


@pytest.mark.parametrize("body, message", [
    ("pid,arrival\nA,0\n", "missing column"),
    ("pid,arrival,burst\nA,0,0\n", "burst > 0"),
    ("pid,arrival,burst\nA,x,2\n", "whole numbers"),
    ("pid,arrival,burst\nA,0,2\nA,1,2\n", "duplicate"),
    ("pid,arrival,burst\n", "no processes"),
])
def test_loader_rejects_bad_files(tmp_path, body, message):
    f = tmp_path / "bad.csv"
    f.write_text(body)
    with pytest.raises(ValueError, match=message):
        load_processes(f)
