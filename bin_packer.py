"""
3D bin packing with First Fit Decreasing heuristic and corner-point placement.

Usage:
    from bin_packer import Item, Bin, pack_items_ffd

    items = [Item("a", 10, 10, 10), Item("b", 5, 5, 20)]
    bin_template = Bin(50, 50, 50)
    result = pack_items_ffd(items, bin_template)
    print(result.summary())
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional, Tuple
import time


@dataclass(frozen=True)
class Item:
    id: str
    width: float
    height: float
    depth: float
    mass: float = 1.0

    @property
    def volume(self) -> float:
        return self.width * self.height * self.depth


@dataclass(frozen=True)
class Bin:
    width: float
    height: float
    depth: float

    @property
    def volume(self) -> float:
        return self.width * self.height * self.depth


@dataclass
class Placement:
    item: Item
    x: float
    y: float
    z: float

    @property
    def end_x(self) -> float:
        return self.x + self.item.width

    @property
    def end_y(self) -> float:
        return self.y + self.item.height

    @property
    def end_z(self) -> float:
        return self.z + self.item.depth

    def intersects(self, other: "Placement") -> bool:
        return not (
            self.end_x <= other.x or other.end_x <= self.x
            or self.end_y <= other.y or other.end_y <= self.y
            or self.end_z <= other.z or other.end_z <= self.z
        )


@dataclass
class PackedBin:
    bin: Bin
    placements: List[Placement] = field(default_factory=list)

    @property
    def used_volume(self) -> float:
        return sum(p.item.volume for p in self.placements)

    @property
    def density(self) -> float:
        return self.used_volume / self.bin.volume if self.bin.volume > 0 else 0.0


@dataclass
class PackingResult:
    bins: List[PackedBin]
    unpacked: List[Item]
    elapsed_ms: float

    @property
    def total_density(self) -> float:
        if not self.bins:
            return 0.0
        total_used = sum(b.used_volume for b in self.bins)
        total_vol = sum(b.bin.volume for b in self.bins)
        return total_used / total_vol if total_vol > 0 else 0.0

    def summary(self) -> str:
        packed_count = sum(len(b.placements) for b in self.bins)
        return (
            f"Packed {packed_count} item(s) into {len(self.bins)} bin(s), "
            f"{len(self.unpacked)} unpacked. "
            f"Density {self.total_density:.1%}, elapsed {self.elapsed_ms:.1f} ms."
        )


def _fits_in_bin(item: Item, container: Bin, x: float, y: float, z: float) -> bool:
    eps = 1e-9
    return (
        x + item.width <= container.width + eps
        and y + item.height <= container.height + eps
        and z + item.depth <= container.depth + eps
    )


def _try_place(
    item: Item,
    packed_bin: PackedBin,
    candidate_points: List[Tuple[float, float, float]],
) -> Optional[Placement]:
    for (x, y, z) in candidate_points:
        if not _fits_in_bin(item, packed_bin.bin, x, y, z):
            continue
        candidate = Placement(item, x, y, z)
        if any(candidate.intersects(p) for p in packed_bin.placements):
            continue
        return candidate
    return None


def pack_items_ffd(items: List[Item], bin_template: Bin) -> PackingResult:
    """
    First Fit Decreasing:
    1. Sort items by volume descending.
    2. For each item, try to place it in the first open bin where it fits.
    3. If no open bin fits, open a new one.
    Within a bin, candidate placement positions are tracked as "corner points."
    """
    start = time.perf_counter()

    sorted_items = sorted(items, key=lambda i: i.volume, reverse=True)
    bins: List[PackedBin] = []
    bin_corners: List[List[Tuple[float, float, float]]] = []
    unpacked: List[Item] = []

    for item in sorted_items:
        placed = False
        for packed_bin, corners in zip(bins, bin_corners):
            placement = _try_place(item, packed_bin, corners)
            if placement is not None:
                packed_bin.placements.append(placement)
                corners.extend([
                    (placement.end_x, placement.y, placement.z),
                    (placement.x, placement.end_y, placement.z),
                    (placement.x, placement.y, placement.end_z),
                ])
                corners.sort(key=lambda c: (c[2], c[1], c[0]))
                placed = True
                break

        if placed:
            continue

        if not _fits_in_bin(item, bin_template, 0.0, 0.0, 0.0):
            unpacked.append(item)
            continue

        new_bin = PackedBin(bin=bin_template)
        new_placement = Placement(item, 0.0, 0.0, 0.0)
        new_bin.placements.append(new_placement)
        new_corners = [
            (new_placement.end_x, 0.0, 0.0),
            (0.0, new_placement.end_y, 0.0),
            (0.0, 0.0, new_placement.end_z),
        ]
        new_corners.sort(key=lambda c: (c[2], c[1], c[0]))
        bins.append(new_bin)
        bin_corners.append(new_corners)

    elapsed_ms = (time.perf_counter() - start) * 1000
    return PackingResult(bins=bins, unpacked=unpacked, elapsed_ms=elapsed_ms)
