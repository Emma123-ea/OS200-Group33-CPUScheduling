"""Shared: reads a process list from a CSV file.

CSV format (header row required):
    pid,arrival,burst,priority
    P1,0,5,2
"""
import csv
from pathlib import Path

from scheduler.models import Process

REQUIRED = {"pid", "arrival", "burst"}


def load_processes(path) -> list:
    path = Path(path)
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"{path.name}: file is empty")
        headers = {h.strip().lower() for h in reader.fieldnames}
        missing = REQUIRED - headers
        if missing:
            raise ValueError(f"{path.name}: missing column(s) {sorted(missing)}")

        processes = []
        seen = set()
        for line_no, row in enumerate(reader, start=2):
            row = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            if not any(row.values()):
                continue  # skip blank lines
            try:
                p = Process(
                    pid=row["pid"],
                    arrival=int(row["arrival"]),
                    burst=int(row["burst"]),
                    priority=int(row.get("priority") or 0),
                )
            except ValueError:
                raise ValueError(f"{path.name} line {line_no}: arrival, burst and priority must be whole numbers")
            if not p.pid:
                raise ValueError(f"{path.name} line {line_no}: pid is blank")
            if p.pid in seen:
                raise ValueError(f"{path.name} line {line_no}: duplicate pid {p.pid}")
            if p.arrival < 0 or p.burst <= 0:
                raise ValueError(f"{path.name} line {line_no}: arrival must be >= 0 and burst > 0")
            seen.add(p.pid)
            processes.append(p)

    if not processes:
        raise ValueError(f"{path.name}: no processes found")
    return processes
