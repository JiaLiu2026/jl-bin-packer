"""Small demo that packs real-ish desk items and saves a 3D visualization per bin."""

from __future__ import annotations
from bin_packer import Item, Bin, pack_items_ffd
from visualize import draw_packed_bin


def main() -> None:
    items = [
        Item("laptop",     35, 25, 3),
        Item("keyboard",   45, 15, 4),
        Item("mouse",      12,  7, 4),
        Item("book_a",     20, 15, 3),
        Item("book_b",     25, 18, 4),
        Item("mug",        10, 10, 12),
        Item("charger",    12,  8, 4),
        Item("headphones", 20, 18, 8),
        Item("notebook",   22, 16, 2),
        Item("cable_box",  15, 10, 5),
    ]
    bin_template = Bin(50, 50, 30)

    result = pack_items_ffd(items, bin_template)
    print(result.summary())

    for i, packed_bin in enumerate(result.bins):
        out_path = f"bin_{i + 1}.png"
        title = f"Bin {i + 1}, density {packed_bin.density:.1%}"
        draw_packed_bin(packed_bin, title=title, out_path=out_path)
        print(f"  wrote {out_path}")

    if result.unpacked:
        print(f"  unpacked (did not fit): {[u.id for u in result.unpacked]}")


if __name__ == "__main__":
    main()
