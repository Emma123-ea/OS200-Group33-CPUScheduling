"""Runs every implemented algorithm on one input file and prints a comparison.

    python main.py data/basic.csv --quantum 2 --context-switch 1 --aging 5
    python main.py data/basic.csv --chart     (Gantt charts)
    python main.py data/basic.csv --live      (live window with sliders)
"""
import argparse

from scheduler import module1_fcfs_sjf, module2_rr_priority, module3_mlfq
from scheduler.models import CS
from scheduler.module3_mlfq import with_context_switches
from scheduler.loader import load_processes

ALL_ALGORITHMS = {
    **module1_fcfs_sjf.ALGORITHMS,
    **module2_rr_priority.ALGORITHMS,
    **module3_mlfq.ALGORITHMS,
}


def run_all(processes, params):
    results, skipped = [], []
    for name, algorithm in ALL_ALGORITHMS.items():
        try:
            result = algorithm(processes, params)
        except NotImplementedError:
            skipped.append(name)
            continue
        if params["context_switch"] > 0:
            result = with_context_switches(result, processes, params["context_switch"])
        results.append(result)
    return results, skipped


def print_table(results):
    header = f"{'Algorithm':<16}{'Avg WT':>9}{'Avg TAT':>9}{'Avg RT':>9}{'CPU %':>8}{'Finish':>8}{'Switches':>10}"
    print(header)
    print("-" * len(header))
    for r in results:
        print(f"{r.algorithm:<16}{r.avg_waiting:>9.2f}{r.avg_turnaround:>9.2f}"
              f"{r.avg_response:>9.2f}{r.cpu_utilisation:>8.1f}{r.total_time:>8}"
              f"{sum(1 for s in r.timeline if s.pid == CS):>10}")


def main():
    parser = argparse.ArgumentParser(description="OS200 CPU scheduling simulator")
    parser.add_argument("input", help="CSV file of processes")
    parser.add_argument("--quantum", type=int, default=2)
    parser.add_argument("--context-switch", type=int, default=0)
    parser.add_argument("--aging", type=int, default=0)
    parser.add_argument("--chart", action="store_true", help="show Gantt charts")
    parser.add_argument("--live", action="store_true",
                        help="open the live window with sliders for quantum, switch cost and aging")
    args = parser.parse_args()

    if args.quantum < 1:
        parser.error("--quantum must be at least 1")
    if args.context_switch < 0 or args.aging < 0:
        parser.error("--context-switch and --aging cannot be negative")

    processes = load_processes(args.input)
    params = {"quantum": args.quantum, "context_switch": args.context_switch, "aging": args.aging}
    results, skipped = run_all(processes, params)

    print(f"Input: {args.input}  ({len(processes)} processes)  params: {params}\n")
    if results:
        print_table(results)
    if skipped:
        print(f"\nNot implemented yet: {', '.join(skipped)}")
    if args.chart and results:
        from scheduler.chart import show_results
        show_results(results, processes)
    if args.live:
        from pathlib import Path
        from scheduler.interactive import run_interactive
        csv_files = sorted(Path(args.input).parent.glob("*.csv"))
        run_interactive(csv_files, args.input, params, run_all, load_processes)


if __name__ == "__main__":
    main()