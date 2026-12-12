# OS200 CPU Scheduling Simulator

Group 33 , Valley View University, Operating Systems, Fall 2026.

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


## Module 3: MLFQ and context-switch cost

Owner: Emmanuel Amponsah (Emma123-ea). Code: `scheduler/module3_mlfq.py`. Tests: `tests/test_module3.py`.

### MLFQ

Three queues. Every process starts in Q0 and the CPU always runs the front process of the highest non-empty queue.

| Queue | Policy | Quantum |
|---|---|---|
| Q0 | Round Robin | `--quantum` (q) |
| Q1 | Round Robin | 2q |
| Q2 | FCFS | none |

- A process that uses its whole quantum drops one level.
- A process that is preempted by a new arrival in a higher queue goes to the back of its own queue and is not demoted.
- The simulation advances one time unit at a time, so preemption is checked every tick.

### Context-switch cost

`--context-switch N` adds a block of N time units each time the CPU moves from one process to a different one. It is applied to every algorithm, not just MLFQ. Idle time and a process continuing to run do not count as a switch. Switch time is shown as `CS` in the timeline and is excluded from CPU utilisation, so a smaller quantum shows more switches and lower utilisation.

Example: `python main.py data/basic.csv --quantum 1 --context-switch 1` gives 10 MLFQ switches and 68.8% CPU use. With `--quantum 4` it gives 6 switches and 78.6%.

### Tests

`python -m pytest tests/test_module3.py` checks demotion, preemption by a new arrival, idle gaps and switch insertion against hand-worked timelines.
