
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def draw_gantt_chart(gantt_chart, algorithm_name="CPU Scheduling"):
    """
    Draw a Gantt chart for a CPU scheduling algorithm.

    Supports normal execution, idle periods,
    context switches, and MLFQ queue labels.
    """

    if not gantt_chart:
        return None

    fig, ax = plt.subplots(figsize=(12, 3))

    process_colors = {}
    default_colors = plt.get_cmap("tab10").colors

    for index, segment in enumerate(gantt_chart):

        pid = segment.get("pid")
        start = segment["start"]
        end = segment["end"]
        event = segment.get("event", "execution")

        if event == "context_switch" or pid is None:
            color = "#F4A261"
            label = "CS"

        elif pid == "IDLE":
            color = "#BDBDBD"
            label = "IDLE"

        else:
            if pid not in process_colors:
                process_colors[pid] = default_colors[
                    len(process_colors) % len(default_colors)
                ]

            color = process_colors[pid]
            label = pid

            if "queue" in segment:
                label = f"{pid} (Q{segment['queue']})"

        ax.barh(
            0,
            end - start,
            left=start,
            height=0.55,
            color=color,
            edgecolor="black"
        )

        ax.text(
            (start + end) / 2,
            0,
            label,
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold"
        )

        ax.text(
            start,
            -0.38,
            str(start),
            ha="center",
            va="top",
            fontsize=8
        )

        if index == len(gantt_chart) - 1:
            ax.text(
                end,
                -0.38,
                str(end),
                ha="center",
                va="top",
                fontsize=8
            )

    legend_items = [
        Patch(facecolor=color, label=pid)
        for pid, color in process_colors.items()
    ]

    legend_items.extend([
        Patch(facecolor="#BDBDBD", label="Idle"),
        Patch(facecolor="#F4A261", label="Context Switch")
    ])

    ax.set_title(f"{algorithm_name} - Gantt Chart")
    ax.set_xlabel("Time")
    ax.set_yticks([])
    ax.set_ylim(-0.65, 0.65)
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    if legend_items:
        ax.legend(handles=legend_items, loc="upper center",
                  bbox_to_anchor=(0.5, -0.45), ncol=4)

    plt.tight_layout()

    return fig
