"""Gantt chart drawing (shared display code).
Owner: Emmanuel Amponsah (Emma123-ea)

draw_gantt draws ONE result on a matplotlib Axes. Processes get a colour
from color_map, idle time is light grey, context switches are hatched.
build_figure stacks one chart per algorithm on the same time axis.
"""
from scheduler.models import CS, IDLE

PALETTE = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2",
           "#B279A2", "#9D755D", "#EECA3B", "#FF9DA6", "#79706E"]
IDLE_COLOR = "#E6E6E6"
CS_COLOR = "#FFFFFF"


def make_color_map(processes):
    """Give every process its own colour, the same in every chart."""
    return {p.pid: PALETTE[i % len(PALETTE)] for i, p in enumerate(processes)}


def draw_gantt(ax, result, color_map, xmax=None):
    """Draw result.timeline on ax as one row of coloured blocks.
    xmax lets several charts share the same time axis."""
    xmax = xmax or result.total_time
    for s in result.timeline:
        width = s.end - s.start
        if s.pid == IDLE:
            ax.barh(0, width, left=s.start, color=IDLE_COLOR, edgecolor="#999999", linewidth=0.8)
        elif s.pid == CS:
            ax.barh(0, width, left=s.start, color=CS_COLOR, edgecolor="#333333",
                    hatch="////", linewidth=0.8)
        else:
            ax.barh(0, width, left=s.start, color=color_map[s.pid],
                    edgecolor="white", linewidth=1.5)
            if width >= 1:
                ax.text(s.start + width / 2, 0, s.pid, ha="center", va="center",
                        color="white", fontsize=9, fontweight="bold")

    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, 0.6)
    ax.set_yticks([])
    ax.set_xticks(range(0, xmax + 1, max(1, xmax // 20)))
    ax.set_title(
        f"{result.algorithm}   avg wait {result.avg_waiting:.2f}   "
        f"avg turnaround {result.avg_turnaround:.2f}   CPU {result.cpu_utilisation:.1f}%",
        loc="left", fontsize=10)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)


def build_figure(results, processes):
    """One Gantt chart per result, stacked, all on the same time axis."""
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch

    color_map = make_color_map(processes)
    xmax = max(r.total_time for r in results)
    fig, axes = plt.subplots(len(results), 1, figsize=(12, 1.7 * len(results) + 1.2),
                             squeeze=False)
    for ax, r in zip(axes[:, 0], results):
        draw_gantt(ax, r, color_map, xmax)
    axes[-1, 0].set_xlabel("time units")

    legend = [Patch(facecolor=c, label=pid) for pid, c in color_map.items()]
    legend.append(Patch(facecolor=IDLE_COLOR, edgecolor="#999999", label="idle"))
    legend.append(Patch(facecolor=CS_COLOR, edgecolor="#333333", hatch="////",
                        label="context switch"))
    fig.legend(handles=legend, loc="lower center", ncol=len(legend), frameon=False)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    return fig


def show_results(results, processes):
    """Open a window with all the charts."""
    import matplotlib.pyplot as plt
    build_figure(results, processes)
    plt.show()