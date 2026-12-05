"""Numerically scout axis-factor and residual degrees for 72226.

Usage: python verification/octic-b23/scout-axis-cone.py FRONTIER.json OUT.json
This screen supplies starting orders for exact tests. Its objective values
and rounded orders do not certify a column or a lower bound.
"""

import argparse
import json
from itertools import combinations
from math import gcd
from pathlib import Path
from runpy import run_path

import clarabel
import numpy as np
from scipy import sparse


def curve_incidence(points, path):
    lines = {}
    for (i, (x, y)), (j, (u, v)) in combinations(enumerate(points), 2):
        a, b = v - y, x - u
        divisor = gcd(a, b)
        if a < 0 or (a == 0 and b < 0):
            divisor = -divisor
        a, b = a // divisor, b // divisor
        lines.setdefault((a, b, a * x + b * y), set()).update((i, j))
    conics = json.loads(path.read_bytes())
    rows = [sorted(line) for line in lines.values()] + conics
    incidence = sparse.csr_matrix((np.ones(sum(map(len, rows))),
                                   [i for row in rows for i in row],
                                   np.r_[0, np.cumsum(list(map(len, rows)))]),
                                  shape=(len(rows), len(points)))
    degree = np.r_[np.ones(len(lines)), 2 * np.ones(len(conics))]
    return incidence, degree


def cone(points, curves, degrees):
    count = len(points)
    rows = sparse.csr_matrix([[int(x + y == k) for k in range(8)] for x, y in points])
    axis = sparse.csr_matrix([[int(x == k) + int(y == k) for k in range(8)] for x, y in points])
    dimension = 16 + count + 1
    normalizer = sparse.coo_matrix((np.ones(8), (np.zeros(8, dtype=int), np.arange(8))),
                                   shape=(1, dimension))
    nonnegative = sparse.hstack((-sparse.eye(dimension - 1), sparse.csr_matrix((dimension - 1, 1))))
    required_orders = sparse.hstack((rows, -axis, -sparse.eye(count), sparse.csr_matrix((count, 1))))
    traces = sparse.hstack((sparse.csr_matrix((len(degrees), 16)), curves, -degrees[:, None]))
    soc_columns = np.r_[dimension - 1, np.arange(16, 16 + count)]
    norm = sparse.coo_matrix((-np.ones(count + 1), (np.arange(count + 1), soc_columns)),
                            shape=(count + 1, dimension))
    matrix = sparse.vstack((normalizer, nonnegative, required_orders, traces, norm), format="csc")
    right = np.r_[1.0, np.zeros(matrix.shape[0] - 1)]
    objective = np.r_[np.zeros(8), 2 * np.ones(8), np.zeros(count), 1.0]
    cones = [clarabel.ZeroConeT(1), clarabel.NonnegativeConeT(matrix.shape[0] - count - 2),
             clarabel.SecondOrderConeT(count + 1)]
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    settings.max_iter = 100
    solver = clarabel.DefaultSolver(sparse.csc_matrix((dimension, dimension)), objective,
                                    matrix, right, cones, settings)
    normalization_slots = matrix.indptr[:8]
    assert (matrix.indices[normalization_slots] == 0).all()
    return solver, matrix, normalization_slots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frontier", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    joins = run_path(str(root / "check-octic-72226-joins.py"))
    points = joins["POINTS"]
    curves, degrees = curve_incidence(points, root / "octic-b17" / "conics6.json")
    solver, matrix, slots = cone(points, curves, degrees)
    corners = json.loads(args.frontier.read_bytes())["open_corners"]
    prospects = []
    for index, entry in enumerate(corners):
        corner = entry["corner"]
        matrix.data[slots] = np.asarray(joins["row_capacities"](corner)) / joins["SCALE"]
        solver.update(A=matrix)
        result = solver.solve()
        assert str(result.status) in {"Solved", "AlmostSolved"}, (corner, result.status)
        prospects.append(dict(corner=corner, cost=result.obj_val, mu=result.x[:8], axis=result.x[8:16]))
        if (index + 1) % 50 == 0:
            print(f"Screened {index + 1} of {len(corners)} corners.", flush=True)
    prospects.sort(key=lambda entry: entry["cost"])
    print(f"Best numerical objective {prospects[0]['cost']:.10f} at {prospects[0]['corner']}.", flush=True)
    print(f"{sum(entry['cost'] < 1 - 1e-6 for entry in prospects)} of {len(corners)} below one.", flush=True)
    args.output.write_text(json.dumps(prospects) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
