# jl-bin-packer

A 3D bin packing optimizer written in Python. Given a list of items with
widths, heights, and depths, pack them into one or more bins of a fixed size
and report the packing density. Includes a benchmark suite and a 3D matplotlib
visualization for each packed bin.

## Why this exists

Packing arbitrary items into fixed-size containers is a classic optimization
problem with real industrial use: fulfillment centers, logistics, palletization,
and packaging automation. This repository implements a practical heuristic
approach (First Fit Decreasing with corner-point placement) and provides a
benchmark suite and 3D visualization so the results are easy to inspect.

## What is in here

- `bin_packer.py` - core data types (`Item`, `Bin`, `Placement`, `PackedBin`,
  `PackingResult`) and the `pack_items_ffd` heuristic.
- `visualize.py` - 3D matplotlib rendering of a packed bin.
- `benchmarks.py` - randomized benchmark suite across several input sizes.
- `demo.py` - a small example with real-ish desk items that writes `bin_N.png`
  files you can view directly.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python demo.py
python benchmarks.py
```

## Results

Measured on a MacBook Air, Python 3.11, with a 50 x 50 x 50 bin template and
randomly generated items (dimensions between 2 and 20 units).

| n_items | bins_used | unpacked | density | ms  |
|---------|-----------|----------|---------|-----|
| 10      | TODO      | TODO     | TODO    | TODO|
| 25      | TODO      | TODO     | TODO    | TODO|
| 50      | TODO      | TODO     | TODO    | TODO|
| 100     | TODO      | TODO     | TODO    | TODO|
| 200     | TODO      | TODO     | TODO    | TODO|

(Run `python benchmarks.py` and paste the output here.)

## What this does not do yet

- **Rotation.** Items are placed in a fixed orientation. Six orientations per
  item would raise density on typical inputs.
- **Mass and center of gravity.** Not tracked.
- **Fragility.** No "fragile on top" or support-surface constraints.
- **Optimality.** Heuristic only. An LP or CP-SAT formulation would pack
  slower but denser.

## Next steps

- Add item rotation (six orientations) and benchmark the density delta.
- Integrate Google OR-Tools CP-SAT solver for small-instance optimal
  comparison.
- Fragility tiers and stacking constraints.
- Benchmark against a standard public dataset (for example, Berkey-Wang bins).

## Author

Jia Luise Liu. Columbia University, Computer Science, May 2026.
