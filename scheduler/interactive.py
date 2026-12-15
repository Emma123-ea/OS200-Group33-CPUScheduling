"""Live Gantt display with controls (shared display code).
Owner: Emmanuel Amponsah (Emma123-ea)

One window: a Gantt chart per algorithm, sliders for quantum, context-switch
cost and aging, and buttons to pick the input file. Every change reruns all
the algorithms and redraws the charts.
"""
from pathlib import Path

from scheduler.chart import IDLE_COLOR, CS_COLOR, draw_gantt, make_color_map


def run_interactive(csv_files, start_file, params, run_all, load_processes):
    """csv_files: list of Paths. run_all and load_processes are passed in
    from main.py so this module does not import main."""
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    from matplotlib.widgets import RadioButtons, Slider

    state = {"file": Path(start_file), "params": dict(params)}

    def compute():
        processes = load_processes(state["file"])
        results, _ = run_all(processes, state["params"])
        return processes, results

    processes, results = compute()
    rows = len(results)
    fig = plt.figure(figsize=(12, 8.5))
    fig.canvas.manager.set_window_title("OS200 CPU scheduling simulator")

    # Chart area: the top part of the window, split evenly between algorithms.
    top, bottom = 0.95, 0.33
    height = (top - bottom) / rows
    axes = [fig.add_axes([0.06, top - (i + 1) * height + 0.04, 0.91, height - 0.08])
            for i in range(rows)]

    # Controls: three sliders on the right, file buttons on the left.
    s_quantum = Slider(fig.add_axes([0.40, 0.20, 0.50, 0.03]), "Quantum",
                       1, 10, valinit=state["params"]["quantum"], valstep=1)
    s_switch = Slider(fig.add_axes([0.40, 0.14, 0.50, 0.03]), "Context switch",
                      0, 5, valinit=state["params"]["context_switch"], valstep=1)
    s_aging = Slider(fig.add_axes([0.40, 0.08, 0.50, 0.03]), "Aging",
                     0, 10, valinit=state["params"]["aging"], valstep=1)
    names = [f.stem for f in csv_files]
    radio = RadioButtons(fig.add_axes([0.03, 0.04, 0.27, 0.22]), names,
                         active=[f.resolve() for f in csv_files].index(state["file"].resolve()))

    def redraw():
        processes, results = compute()
        color_map = make_color_map(processes)
        xmax = max(r.total_time for r in results)
        for ax, r in zip(axes, results):
            ax.clear()
            draw_gantt(ax, r, color_map, xmax)
        axes[-1].set_xlabel("time units")
        for old in list(fig.legends):
            old.remove()
        handles = [Patch(facecolor=c, label=pid) for pid, c in color_map.items()]
        handles.append(Patch(facecolor=IDLE_COLOR, edgecolor="#999999", label="idle"))
        handles.append(Patch(facecolor=CS_COLOR, edgecolor="#333333", hatch="////",
                             label="context switch"))
        fig.legend(handles=handles, loc="lower center", ncol=len(handles),
                   frameon=False, bbox_to_anchor=(0.5, 0.0))
        fig.canvas.draw_idle()

    def on_slider(_):
        state["params"] = {"quantum": int(s_quantum.val),
                           "context_switch": int(s_switch.val),
                           "aging": int(s_aging.val)}
        redraw()

    def on_file(label):
        state["file"] = csv_files[names.index(label)]
        redraw()

    s_quantum.on_changed(on_slider)
    s_switch.on_changed(on_slider)
    s_aging.on_changed(on_slider)
    radio.on_clicked(on_file)
    redraw()
    fig.interactive_widgets = (s_quantum, s_switch, s_aging, radio)  # keep alive
    plt.show()
    return fig