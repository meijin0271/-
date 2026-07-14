"""
cut_graph_integrated_information.py

This script creates a simple figure showing how cutting a directed graph can
destroy integrated information.

Topic:
    3. how cutting a graph can destroy integrated information

Run:
    python cut_graph_integrated_information.py
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch


def draw_node(ax, xy, label):
    """Draw one node with a label."""
    node = Circle(xy, radius=0.18, fill=False, linewidth=2)
    ax.add_patch(node)
    ax.text(xy[0], xy[1], label, ha="center", va="center", fontsize=14)


def draw_edge(ax, start, end, rad=0.0):
    """Draw one directed edge."""
    edge = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=18,
        linewidth=2,
        connectionstyle=f"arc3,rad={rad}",
        shrinkA=8,
        shrinkB=8,
    )
    ax.add_patch(edge)


def setup_graph_axis(ax):
    """Prepare the axis used for graph drawings."""
    ax.set_xlim(-0.2, 2.2)
    ax.set_ylim(-0.7, 1.0)
    ax.set_aspect("equal")
    ax.axis("off")


def draw_original_graph(ax):
    """Draw the original coupled graph."""
    setup_graph_axis(ax)

    A = (0.45, 0.2)
    B = (1.55, 0.2)

    draw_node(ax, A, "A")
    draw_node(ax, B, "B")

    # Cross-partition interactions.
    draw_edge(ax, (0.65, 0.32), (1.35, 0.32), rad=0.25)   # A -> B
    draw_edge(ax, (1.35, 0.08), (0.65, 0.08), rad=0.25)   # B -> A

    ax.set_title("Original graph: coupled system", fontsize=12)
    ax.text(1.0, -0.45, "A and B influence each other", ha="center", fontsize=10)


def draw_cut_graph(ax):
    """Draw the graph after cutting the connection between A and B."""
    setup_graph_axis(ax)

    A = (0.45, 0.2)
    B = (1.55, 0.2)

    draw_node(ax, A, "A")
    draw_node(ax, B, "B")

    # Partition line.
    ax.plot([1.0, 1.0], [-0.45, 0.85], linestyle="--", linewidth=2)

    ax.set_title("Cut graph: partitioned system", fontsize=12)
    ax.text(1.0, -0.45, "Cross-partition influence is removed", ha="center", fontsize=10)


def main():
    # Simple educational proxy:
    # phi = number of directed edges crossing the partition.
    phi_original = 2
    phi_cut = 0

    fig = plt.figure(figsize=(11, 4.8))

    ax1 = fig.add_subplot(1, 3, 1)
    draw_original_graph(ax1)

    ax2 = fig.add_subplot(1, 3, 2)
    draw_cut_graph(ax2)

    ax3 = fig.add_subplot(1, 3, 3)
    ax3.bar(["Original", "Cut"], [phi_original, phi_cut])
    ax3.set_ylim(0, 2.5)
    ax3.set_ylabel("Integrated information proxy φ")
    ax3.set_title("Loss of integration after cutting", fontsize=12)
    ax3.text(0, phi_original + 0.08, str(phi_original), ha="center", fontsize=12)
    ax3.text(1, phi_cut + 0.08, str(phi_cut), ha="center", fontsize=12)

    fig.suptitle("Cutting a Graph Can Destroy Integrated Information", fontsize=15)
    fig.tight_layout()

    output_file = "graph_cut_integrated_information_fixed.png"
    fig.savefig(output_file, dpi=200)
    print(f"Saved figure as {output_file}")


if __name__ == "__main__":
    main()
