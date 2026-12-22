"""Matplotlib 3D visualization of packed bins."""

from __future__ import annotations
from typing import Optional

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from bin_packer import PackedBin


def _draw_box(ax, x, y, z, w, h, d, color="tab:blue", label=""):
    corners = np.array([
        [x,     y,     z],
        [x + w, y,     z],
        [x + w, y + h, z],
        [x,     y + h, z],
        [x,     y,     z + d],
        [x + w, y,     z + d],
        [x + w, y + h, z + d],
        [x,     y + h, z + d],
    ])
    faces = [
        [corners[0], corners[1], corners[2], corners[3]],
        [corners[4], corners[5], corners[6], corners[7]],
        [corners[0], corners[1], corners[5], corners[4]],
        [corners[2], corners[3], corners[7], corners[6]],
        [corners[1], corners[2], corners[6], corners[5]],
        [corners[0], corners[3], corners[7], corners[4]],
    ]
    poly = Poly3DCollection(
        faces, alpha=0.65, facecolor=color, edgecolor="black", linewidth=0.5
    )
    ax.add_collection3d(poly)

    if label:
        cx, cy, cz = x + w / 2, y + h / 2, z + d / 2
        ax.text(cx, cy, cz, label, fontsize=7, ha="center", va="center")


def draw_packed_bin(
    packed_bin: PackedBin,
    title: str = "",
    out_path: Optional[str] = None,
    show_labels: bool = True,
) -> None:
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    bw, bh, bd = packed_bin.bin.width, packed_bin.bin.height, packed_bin.bin.depth
    ax.set_xlim(0, bw)
    ax.set_ylim(0, bh)
    ax.set_zlim(0, bd)

    colors = plt.cm.tab20.colors

    for i, placement in enumerate(packed_bin.placements):
        _draw_box(
            ax,
            placement.x, placement.y, placement.z,
            placement.item.width, placement.item.height, placement.item.depth,
            color=colors[i % len(colors)],
            label=placement.item.id if show_labels else "",
        )

    # Bin outline
    outline = np.array([
        [0, 0, 0], [bw, 0, 0], [bw, bh, 0], [0, bh, 0],
        [0, 0, bd], [bw, 0, bd], [bw, bh, bd], [0, bh, bd],
    ])
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    for a, b in edges:
        ax.plot(*zip(outline[a], outline[b]), color="black", linewidth=0.4, alpha=0.4)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title(title or f"Density {packed_bin.density:.1%}")

    if out_path:
        fig.savefig(out_path, dpi=120, bbox_inches="tight")
    else:
        plt.show()
    plt.close(fig)
