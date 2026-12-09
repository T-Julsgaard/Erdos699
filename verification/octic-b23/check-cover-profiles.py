"""Replay the exact profile enumeration and interpolation at the hard corner."""

import argparse
import json
import subprocess
from math import comb
from pathlib import Path
from runpy import run_path

from flint import fmpz_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def interpolation_rows(points, degree):
    terms = [(a, d - a) for d in range(degree + 1) for a in range(d + 1)]
    return [
        [[comb(a, i) * comb(b, j) * x**(a - i) * y**(b - j) if a >= i and b >= j else 0
          for a, b in terms] for i, j in terms]
        for x, y in points
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree", type=int, nargs="?", default=5, choices=range(5, 11))
    parser.add_argument("--cover-only", action="store_true", help="omit the Newton-sum conditions")
    args = parser.parse_args()
    degree = args.degree
    points = run_path(str(HERE.parent / "check-octic-72226-joins.py"))["POINTS"]
    jets = interpolation_rows(points, degree)
    dimension = comb(degree + 2, 2)
    checked = 0
    fewest = None
    command = ["node", str(HERE / "enumerate-cover-profiles.mjs"), str(degree), "34567210"]
    if args.cover_only:
        command.append("--cover-only")
    with subprocess.Popen(command, stdout=subprocess.PIPE, text=True, encoding="utf-8") as search:
        assert search.stdout is not None
        for line in search.stdout:
            profile = json.loads(line)
            matrix = [row for i, order in profile for row in jets[i][:comb(order + 1, 2)]]
            if nmod_mat(matrix, 1009).rank() != dimension:
                assert fmpz_mat(matrix).rank() == dimension, profile
            checked += 1
            fewest = len(matrix) if fewest is None else min(fewest, len(matrix))
        assert search.wait() == 0
    if fewest is not None:
        print(f"Degree {degree}: {checked:,} profiles checked, all of rank {dimension}.")
        print(f"Each profile imposes at least {fewest} conditions.")
    else:
        print(f"Degree {degree}: no profiles survive the necessary conditions.")


if __name__ == "__main__":
    main()
