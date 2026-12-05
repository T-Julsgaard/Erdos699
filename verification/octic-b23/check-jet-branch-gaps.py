"""Measure the target deficits for one-step joins using the recorded jets.

Usage: python verification/octic-b23/check-jet-branch-gaps.py EDGES.json OPEN.json
OPEN comes from check-octic-72226-joins.py with both jet directories and
Newton heights. The calculation considers only joins from the recorded jets.
"""

import argparse
import json
from fractions import Fraction
from math import floor
from pathlib import Path
from runpy import run_path
from statistics import median


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def minimum_targets(corner, columns, joins, losses, height):
    scale = joins["SCALE"]
    capacities = joins["row_capacities"](corner)
    targets = [scale + 1] * len(joins["PRIMES"])
    for mu, degree, bits in columns:
        gain = Fraction(sum(order * cap for order, cap in zip(mu, capacities)), scale) - degree
        fixed = bits + joins["row_constant"](mu, corner, losses)
        assert height * gain <= fixed
        for i, row in enumerate(joins["ROWS"]):
            if not mu[row]:
                continue
            offset = max(0, scale - corner[1] - corner[2]) if row == 1 else 0
            increase = floor((scale * (fixed - height * gain) + mu[row] * height * offset)
                             / (mu[row] * (height - 8))) + 1
            targets[i] = min(targets[i], corner[i] + increase)
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edges", type=Path)
    parser.add_argument("open_corners", type=Path)
    parser.add_argument("--height-bits", type=int, default=72953120)
    args = parser.parse_args()
    if args.height_bits <= 8:
        parser.error("--height-bits must exceed eight")
    root = Path(__file__).resolve().parents[1]
    joins = run_path(str(root / "check-octic-72226-joins.py"))
    columns = []
    for dirname in ("octic-b21", "octic-b23"):
        for path in (root / dirname / "columns").glob("*.json"):
            record = read(path)
            columns.append((record["row_multiplicities"], record["column_degree"],
                            joins["jet_column_bounds"](record, newton_height=True)))
    primes = joins["PRIMES"]
    clauses = [tuple((primes.index(int(p)), target) for p, target in edge["targets"].items())
               for edge in read(args.edges)["edges"]]
    losses = joins["row_losses"]()
    result = []
    for entry in read(args.open_corners)["open_corners"]:
        corner = entry["corner"]
        required = minimum_targets(corner, columns, joins, losses, args.height_bits)
        margin = max(min(target - required[i] for i, target in clause) for clause in clauses)
        result.append((margin, corner, required))
    if result:
        worst, corner, targets = min(result)
        print(f"{len(result)} corners. Best-clause margins in mesh units: "
              f"worst {worst}, median {median(row[0] for row in result)}, best {max(result)[0]}.")
        print(f"Worst corner {corner}, required targets {targets}.")
    else:
        print("No open corners.")


if __name__ == "__main__":
    main()
