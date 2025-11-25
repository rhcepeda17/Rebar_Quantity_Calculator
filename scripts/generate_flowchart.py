#!/usr/bin/env python3
"""Generate an improved, landscape-oriented design procedure flowchart."""

from __future__ import annotations

import textwrap
from pathlib import Path
from typing import Dict, Tuple

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


Coord = Tuple[float, float]
NodeSpec = Dict[str, object]


COLORS = {
    "deep_blue": "#1f2937",
    "accent": "#f9e2ae",
    "soft_gray": "#f5f5f4",
    "outline": "#94a3b8",
    "primary_text": "#0f172a",
    "secondary_text": "#475569",
    "arrow": "#111827",
    "callout_bg": "#eef2ff",
    "callout_border": "#c7d2fe",
}


def format_text(text: str, width: int) -> str:
    """Wrap text while keeping bullet formatting readable."""
    lines = []
    for paragraph in text.strip().split("\n"):
        paragraph = paragraph.rstrip()
        if not paragraph:
            lines.append("")
            continue
        bullet = paragraph.lstrip().startswith("•")
        subsequent_indent = "   " if bullet else ""
        lines.append(
            textwrap.fill(
                paragraph,
                width=width,
                replace_whitespace=False,
                subsequent_indent=subsequent_indent,
            )
        )
    return "\n".join(lines)


def draw_node(ax, *, text: str, center: Coord, size: Coord, facecolor: str,
              edgecolor: str, font_size: int = 12, bold: bool = False,
              boxstyle: str = "round,pad=0.3,rounding_size=0.02",
              text_color: str = COLORS["primary_text"], wrap: int = 34,
              linestyle: str = "-", linewidth: float = 1.8) -> None:
    """Draw a rounded rectangle node with centered text."""
    width, height = size
    x = center[0] - width / 2
    y = center[1] - height / 2
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle=boxstyle,
            linewidth=linewidth,
            edgecolor=edgecolor,
            facecolor=facecolor,
            linestyle=linestyle,
        )
    )
    ax.text(
        center[0],
        center[1],
        format_text(text, wrap),
        ha="center",
        va="center",
        fontsize=font_size,
        fontweight="semibold" if bold else "medium",
        color=text_color,
    )


def anchor(node: NodeSpec, side: str) -> Coord:
    """Return coordinates for a specific anchor on a node."""
    cx, cy = node["center"]
    width, height = node["size"]
    dx = width / 2
    dy = height / 2
    return {
        "top": (cx, cy + dy),
        "bottom": (cx, cy - dy),
        "left": (cx - dx, cy),
        "right": (cx + dx, cy),
    }[side]


def draw_arrow(ax, start: Coord, end: Coord, *, color: str = COLORS["arrow"],
               linewidth: float = 1.6, linestyle: str = "-",
               connectionstyle: str = "arc3,rad=0.0",
               arrowstyle: str = "-|>", alpha: float = 1.0) -> None:
    """Draw an arrow between two coordinates."""
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(
            arrowstyle=arrowstyle,
            linewidth=linewidth,
            color=color,
            linestyle=linestyle,
            connectionstyle=connectionstyle,
            alpha=alpha,
            shrinkA=0,
            shrinkB=0,
        ),
    )


def connect(ax, nodes: Dict[str, NodeSpec], start_key: str, end_key: str, *,
            start_side: str = "bottom", end_side: str = "top", **kwargs) -> None:
    """Helper to connect two nodes by their anchors."""
    start = anchor(nodes[start_key], start_side)
    end = anchor(nodes[end_key], end_side)
    draw_arrow(ax, start, end, **kwargs)


def main() -> None:
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.patch.set_facecolor("#f8fafc")
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.2, 1.02)
    ax.axis("off")

    nodes: Dict[str, NodeSpec] = {
        "title": dict(
            text="Design Procedure Flowchart",
            center=(0.5, 0.94),
            size=(0.78, 0.08),
            facecolor=COLORS["deep_blue"],
            edgecolor=COLORS["deep_blue"],
            font_size=20,
            bold=True,
            text_color="#ffffff",
            wrap=40,
            boxstyle="round,pad=0.4,rounding_size=0.06",
        ),
        "input_data": dict(
            text=(
                "Input Data\n"
                "• IFC drawings (hard + soft copies)\n"
                "• Specifications, when available\n"
                "• Contract or Purchase Order\n"
                "• Contract Summary Sheet (CSS)"
            ),
            center=(0.5, 0.78),
            size=(0.6, 0.18),
            facecolor="#ffffff",
            edgecolor=COLORS["outline"],
            wrap=50,
        ),
        "kickoff": dict(
            text="Kick-off Meeting",
            center=(0.5, 0.63),
            size=(0.26, 0.09),
            facecolor=COLORS["soft_gray"],
            edgecolor=COLORS["outline"],
            bold=True,
        ),
        "detailing": dict(
            text='Detailing begins to prepare the\n"General Arrangement Drawing"',
            center=(0.5, 0.5),
            size=(0.48, 0.13),
            facecolor=COLORS["accent"],
            edgecolor="#f59e0b",
            wrap=44,
        ),
        "client_review_1": dict(
            text="Client — Review & Approval (Stage 1)",
            center=(0.5, 0.38),
            size=(0.4, 0.1),
            facecolor="#ffffff",
            edgecolor=COLORS["outline"],
            bold=True,
        ),
        "design_calcs": dict(
            text="Design Calculations",
            center=(0.28, 0.25),
            size=(0.26, 0.09),
            facecolor="#edf2fb",
            edgecolor="#94a3b8",
            bold=True,
        ),
        "fabrication_drawings": dict(
            text="Fabrication Drawings",
            center=(0.72, 0.25),
            size=(0.3, 0.09),
            facecolor="#e0f2fe",
            edgecolor="#38bdf8",
            bold=True,
        ),
        "client_review_2": dict(
            text="Client — Review & Approval (Stage 2)",
            center=(0.5, 0.16),
            size=(0.4, 0.1),
            facecolor="#ffffff",
            edgecolor=COLORS["outline"],
            bold=True,
        ),
        "design_changes": dict(
            text="Design Changes (If Applicable)",
            center=(0.5, 0.06),
            size=(0.34, 0.09),
            facecolor="#fff7ed",
            edgecolor="#fb923c",
            wrap=40,
        ),
        "fabrication_check": dict(
            text="Fabrication Drawings Checking\n(By Senior Detailer)",
            center=(0.78, -0.02),
            size=(0.32, 0.1),
            facecolor="#ecfccb",
            edgecolor="#65a30d",
            wrap=44,
        ),
        "release": dict(
            text="Release Fabrication Drawings\nto Production Department",
            center=(0.22, -0.02),
            size=(0.36, 0.1),
            facecolor="#dbeafe",
            edgecolor="#2563eb",
            wrap=46,
        ),
        "local_verification": dict(
            text="Local Verification & Review\n(SAC-QF-DESN-12)",
            center=(0.85, 0.5),
            size=(0.22, 0.11),
            facecolor="#eef2ff",
            edgecolor=COLORS["callout_border"],
            wrap=36,
        ),
        "duration_sheet": dict(
            text="Project Design Duration\nEstimation Sheet\n(SAC-QF-DESN-03)",
            center=(0.14, 0.78),
            size=(0.2, 0.16),
            facecolor=COLORS["callout_bg"],
            edgecolor=COLORS["callout_border"],
            wrap=34,
            font_size=10,
        ),
        "team_schedule": dict(
            text="Master Design & Team Schedule\n(SAC-QF-DESN-04)",
            center=(0.14, 0.6),
            size=(0.2, 0.14),
            facecolor=COLORS["callout_bg"],
            edgecolor=COLORS["callout_border"],
            wrap=34,
            font_size=10,
        ),
        "design_change_form": dict(
            text="Design Change Form\n(SAC-QF-DESN-13)",
            center=(0.86, 0.16),
            size=(0.2, 0.12),
            facecolor=COLORS["callout_bg"],
            edgecolor=COLORS["callout_border"],
            wrap=30,
            font_size=10,
        ),
        "document_transmittal": dict(
            text="Document Transmittal Sheet\n(SAC-QF-DESN-01)",
            center=(0.5, -0.12),
            size=(0.26, 0.1),
            facecolor=COLORS["callout_bg"],
            edgecolor=COLORS["callout_border"],
            wrap=34,
            font_size=10,
        ),
    }

    # Draw all nodes
    for spec in nodes.values():
        draw_node(
            ax,
            text=spec["text"],
            center=spec["center"],
            size=spec["size"],
            facecolor=spec["facecolor"],
            edgecolor=spec["edgecolor"],
            font_size=spec.get("font_size", 12),
            bold=spec.get("bold", False),
            boxstyle=spec.get("boxstyle", "round,pad=0.3,rounding_size=0.02"),
            text_color=spec.get("text_color", COLORS["primary_text"]),
            wrap=spec.get("wrap", 34),
            linestyle=spec.get("linestyle", "-"),
            linewidth=spec.get("linewidth", 1.8),
        )

    # Main process flow connections
    connect(ax, nodes, "title", "input_data", start_side="bottom", end_side="top", linestyle=":", alpha=0.4)
    connect(ax, nodes, "input_data", "kickoff")
    connect(ax, nodes, "kickoff", "detailing")
    connect(ax, nodes, "detailing", "client_review_1")
    connect(ax, nodes, "client_review_1", "design_calcs", end_side="top", start_side="bottom", connectionstyle="arc3,rad=0.2")
    connect(ax, nodes, "client_review_1", "fabrication_drawings", end_side="top", start_side="bottom", connectionstyle="arc3,rad=-0.2")
    connect(ax, nodes, "design_calcs", "client_review_2", connectionstyle="arc3,rad=0.2")
    connect(ax, nodes, "fabrication_drawings", "client_review_2", connectionstyle="arc3,rad=-0.2")
    connect(ax, nodes, "client_review_2", "design_changes")
    connect(ax, nodes, "design_changes", "fabrication_check", start_side="right", end_side="top", connectionstyle="arc3,rad=-0.2")
    connect(ax, nodes, "fabrication_check", "release", start_side="left", end_side="top", connectionstyle="arc3,rad=0.1")

    # Iteration loop back to detailing
    draw_arrow(
        ax,
        start=anchor(nodes["design_changes"], "top"),
        end=(nodes["detailing"]["center"][0] - 0.26, nodes["detailing"]["center"][1] + nodes["detailing"]["size"][1] / 2),
        linestyle="--",
        connectionstyle="arc3,rad=0.45",
        alpha=0.6,
    )

    # Connections to callouts
    connect(ax, nodes, "duration_sheet", "input_data", start_side="right", end_side="left", linestyle="--", arrowstyle="->", color=COLORS["outline"])
    connect(ax, nodes, "team_schedule", "kickoff", start_side="right", end_side="left", linestyle="--", arrowstyle="->", color=COLORS["outline"])
    connect(ax, nodes, "detailing", "local_verification", start_side="right", end_side="left", linestyle="-.", color=COLORS["arrow"])
    connect(ax, nodes, "local_verification", "design_changes", start_side="bottom", end_side="right", linestyle="-.", color=COLORS["arrow"])
    connect(ax, nodes, "design_changes", "design_change_form", start_side="top", end_side="left", linestyle="--", arrowstyle="->", color=COLORS["outline"])
    connect(ax, nodes, "release", "document_transmittal", start_side="bottom", end_side="top", linestyle="--", arrowstyle="->", color=COLORS["outline"])
    connect(ax, nodes, "release", "design_changes", start_side="top", end_side="left", linestyle=":", arrowstyle="->", color=COLORS["outline"], alpha=0.6)

    output_path = Path("assets/design_procedure_flowchart.png")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    print(f"Flowchart saved to {output_path.resolve()}")


if __name__ == "__main__":
    main()
