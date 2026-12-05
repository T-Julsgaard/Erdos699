"""Compare unions of unresolved cofactor boxes in the unit exponent cube."""

import argparse
import json
from fractions import Fraction
from itertools import groupby
from pathlib import Path


SCALE = 10000


def read(path):
    corners = [tuple(row["corner"]) for row in json.loads(path.read_bytes())["open_corners"]]
    assert all(len(corner) == 4 and all(0 <= x <= SCALE for x in corner) for corner in corners)
    return sorted(corners)


def outside(corners, other):
    return sum(not any(all(a >= b for a, b in zip(corner, bound)) for bound in other) for corner in corners)


def volume(corners):
    y, z = (sorted({0, SCALE, *(corner[i] for corner in corners)}) for i in (1, 2))
    yi, zi = ({value: i for i, value in enumerate(coords)} for coords in (y, z))
    widths = [b - a for a, b in zip(y, y[1:])]
    lengths = [b - a for a, b in zip(z, z[1:])]
    lower = [[SCALE] * len(lengths) for _ in widths]
    total = section = x0 = 0
    for x, slab in groupby(corners, key=lambda corner: corner[0]):
        total += section * (x - x0)
        x0 = x
        for _, py, pz, pt in slab:
            for j in range(yi[py], len(widths)):
                for k in range(zi[pz], len(lengths)):
                    if lower[j][k] > pt:
                        section += widths[j] * lengths[k] * (lower[j][k] - pt)
                        lower[j][k] = pt
    return total + section * (SCALE - x0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    args = parser.parse_args()
    old, new = read(args.old), read(args.new)
    print(f"Lower corners: {len(old)} before, {len(new)} after. "
          f"{outside(old, new)} old corners outside the new union, {outside(new, old)} new corners outside the old union.")
    initial, final = volume(old), volume(new)
    print(f"Unit-cube volume: {initial}/{SCALE**4} before, {final}/{SCALE**4} after.")
    if initial:
        change = Fraction(initial - final, initial)
        print(f"Relative volume reduction: {float(change):.8%}.")


if __name__ == "__main__":
    main()
