# OS200 CPU Scheduling Simulator

Group NN, Valley View University, Operating Systems, Fall 2026.

Simulates CPU scheduling algorithms on process lists read from CSV files,
compares them in one table, and draws Gantt charts.

## Team and modules

| Member | GitHub | Module |
|---|---|---|
| <name> | <username> | Module 1: FCFS, SJF, SRTF |
| <name> | <username> | Module 2: Round Robin, Priority with aging |
| <name> | <username> | Module 3: MLFQ, context-switch cost |

Shared work: input loader (<name>), comparison table (<name>), Gantt chart display (<name>), README (<name>).

## Install

Requires Python 3.10 or newer.

```
pip install -r requirements.txt
```

## Run

```
python main.py data/basic.csv --quantum 2 --context-switch 1 --aging 5
```

| Option | Meaning | Default |
|---|---|---|
| `--quantum` | Time quantum for Round Robin and MLFQ top queue | 2 |
| `--context-switch` | Time units lost per context switch | 0 |
| `--aging` | Priority improves by 1 every this many units waited (0 = off) | 0 |

## Input format

```
pid,arrival,burst,priority
P1,0,5,3
```

`priority` is optional (lower number = higher priority). Test files:

- `data/basic.csv`: standard textbook-style case
- `data/mixed.csv`: long and short jobs mixed, shows convoy effect and starvation
- `data/edge_idle_and_ties.csv`: edge case with equal arrivals, equal bursts and an idle gap

## Test

```
python -m pytest
```

## Use of AI tools

<Describe how the group used AI tools, as the brief requires.>
