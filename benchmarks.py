"""Randomized benchmark suite for the FFD bin packer."""

from __future__ import annotations
import random
from typing import List

from bin_packer import Item, Bin, pack_items_ffd


def random_items(n: int, max_dim: float = 20.0, seed: int = 42) -> List[Item]:
    rng = random.Random(seed)
    items = []
    for i in range(n):
        w = rng.uniform(2, max_dim)
        h = rng.uniform(2, max_dim)
        d = rng.uniform(2, max_dim)
        items.append(Item(id=f"it-{i:03d}", width=w, height=h, depth=d))
    return items


def run_benchmark_suite() -> None:
    bin_template = Bin(50, 50, 50)
    sizes = [10, 25, 50, 100, 200]

    print(f"Bin template: {bin_template.width} x {bin_template.height} x {bin_template.depth}")
    print(f"{'n_items':>8} | {'bins_used':>10} | {'unpacked':>8} | {'density':>8} | {'ms':>7}")
    print("-" * 55)

    for n in sizes:
        items = random_items(n)
        result = pack_items_ffd(items, bin_template)
        print(
            f"{n:>8} | {len(result.bins):>10} | "
            f"{len(result.unpacked):>8} | "
            f"{result.total_density:>7.1%} | "
            f"{result.elapsed_ms:>7.1f}"
        )


if __name__ == "__main__":
    run_benchmark_suite()
