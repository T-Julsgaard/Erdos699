"""Search fixed-degree integer jet orders near an axis-cone solution.

Usage: python verification/octic-b23/scout-axis-integer.py CONE.json OUT.json
This is a numerical search for inputs to check-axis-jet.py. Trace cuts are
necessary for full rank, and the rank still needs a separate exact check.
This search varies the orders at the first four coordinate shifts.
"""

import argparse
import json
from fractions import Fraction
from math import floor
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy import sparse
from scipy.optimize import Bounds, LinearConstraint, milp


def jet_count(r, diagonal):
    return (r + 1)**2 // 4 if diagonal else r * (r + 1) // 2


def support(n, cut, diagonal):
    return jet_count(n, diagonal) - jet_count(np.maximum(n - cut, 0), diagonal)


def trace_tests(points):
    x, y = points.T
    increments = [[int(a == k) + int(b == k) for a, b in points] for k in range(8)]
    increments.extend((x + y == k).astype(int).tolist() for k in range(8))
    masks = (np.arange(1 << 16)[:, None] >> np.arange(16)) & 1
    return masks @ np.asarray(increments), masks @ np.repeat([2, 1], 8)


def trace_cut(orders, removed, diagonal, degree):
    """Affine minorant of the restricted jets, exact at the current orders."""
    off = ~diagonal
    at = orders[off]
    off_value = support(at, removed[off], False)
    off_slope = off_value - support(at - 1, removed[off], False)
    constant = int((off_value - at * off_slope).sum())
    order_coefficients = np.zeros(len(orders), dtype=int)
    order_coefficients[off] = off_slope
    quotient_coefficients, parity_coefficients = [], []
    q_values = np.arange(degree // 2 + 2)
    for r, k in zip(orders[diagonal], removed[diagonal]):
        q, parity = divmod(r, 2)
        same = support(2 * q_values + parity, k, True)
        slope = int(same[q] - same[q - 1]) if q else int(same[1] - same[0])
        intercept_0 = int((support(2 * q_values, k, True) - slope * q_values).min())
        intercept_1 = int((support(2 * q_values + 1, k, True) - slope * q_values).min())
        constant += intercept_0
        quotient_coefficients.append(slope)
        parity_coefficients.append(intercept_1 - intercept_0)
    return np.r_[np.zeros(12, dtype=int), order_coefficients, quotient_coefficients, parity_coefficients], constant


def search(prospect, weight, degree, data):
    joins, points, representative, diagonal, traces, trace_degrees, curves, curve_degrees = data
    count = len(points)
    diagonals = int(diagonal.sum())
    dimensions = 12 + count + 2 * diagonals
    scale = joins["SCALE"]
    caps = np.asarray(joins["row_capacities"](prospect["corner"]))
    direction = np.asarray(prospect["mu"] + prospect["axis"][:4])
    midpoint = np.rint(weight * direction).astype(int)
    lower = np.r_[np.maximum(0, midpoint - 3), np.zeros(count + 2 * diagonals)]
    upper = np.r_[midpoint + 3, np.repeat(degree + 1, count),
                  np.repeat((degree + 1) // 2, diagonals), np.ones(diagonals)]

    need = np.zeros((count, dimensions), dtype=int)
    for i, (x, y) in enumerate(points):
        need[i, x + y] = 1
        for coordinate in (x, y):
            if coordinate < 4:
                need[i, 8 + coordinate] -= 1
        need[i, 12 + i] = -1
    parity = np.zeros((diagonals, dimensions), dtype=int)
    for i, k in enumerate(np.flatnonzero(diagonal)):
        parity[i, 12 + k] = 1
        parity[i, 12 + count + i] = -2
        parity[i, 12 + count + diagonals + i] = -1

    residual_columns = np.arange(12, 12 + count)[representative]
    limits = sparse.coo_matrix(curves)
    curve_load = sparse.csr_matrix((limits.data, (limits.row, residual_columns[limits.col])),
                                   shape=(len(curve_degrees), dimensions))
    maximum_orders = (need[:, :12].clip(0, None) @ upper[:12]
                      + need[:, :12].clip(None, 0) @ lower[:12]).clip(0)
    relevant = np.asarray(curve_load[:, 12:12 + count] @ maximum_orders) > curve_degrees * degree + 1
    constraints = [LinearConstraint(need, -np.inf, 0), LinearConstraint(parity, 0, 0),
                   LinearConstraint(curve_load[relevant], -np.inf, curve_degrees[relevant] * degree + 1)]
    objective = np.r_[-caps, np.repeat(2 * scale, 4), np.zeros(dimensions - 12)]
    spare_degree = degree - trace_degrees
    monomials = ((degree + 2) // 2) * ((degree + 3) // 2)
    trace_capacity = monomials - ((spare_degree + 2) // 2).clip(0) * ((spare_degree + 3) // 2).clip(0)
    trace_cut_rows, trace_cut_bounds = [], []
    for _ in range(25):
        current_constraints = constraints + [LinearConstraint(trace_cut_rows, -np.inf, trace_cut_bounds)] if trace_cut_rows else constraints
        solution = milp(objective, integrality=np.ones(dimensions), bounds=Bounds(lower, upper),
                        constraints=current_constraints, options={"time_limit": 3.0})
        if solution.x is None:
            return None
        proposal = np.rint(solution.x).astype(int)
        positive_degree = degree + 1
        gain = -int(objective @ proposal) - scale * positive_degree
        if gain <= 0:
            return None
        residual = (need[:, :12] @ proposal[:12]).clip(0)
        if (residual > degree + 1).any():
            return None
        observed = np.where(diagonal, jet_count(residual, True), jet_count(residual, False))
        rank = int(observed.sum())
        after = np.maximum(0, residual - traces)
        remaining = np.where(diagonal, jet_count(after, True), jet_count(after, False)).sum(axis=1)
        deficits = rank - remaining - trace_capacity
        if rank <= monomials and deficits.max() <= 0:
            if (curve_load[:, 12:12 + count] @ residual > curve_degrees * degree + 1).any():
                return None
            mu = proposal[:8].tolist()
            axis = proposal[8:12].tolist() + [0] * 4
            return dict(corner=prospect["corner"], mu=mu, axis=axis, residual_degree=degree,
                        degree=int(2 * sum(axis) + positive_degree), need=rank, gain_units=gain)
        failures = [(traces[i], int(trace_capacity[i])) for i in np.argsort(deficits)[-8:] if deficits[i] > 0]
        if rank > monomials:
            failures.append((np.repeat(degree + 1, count), monomials))
        for removed, limit in failures:
            coefficients, constant = trace_cut(residual, removed, diagonal, degree)
            witness = np.r_[proposal[:12], residual, residual[diagonal] // 2, residual[diagonal] % 2]
            assert coefficients @ witness + constant > limit
            trace_cut_rows.append(coefficients)
            trace_cut_bounds.append(limit - constant)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cone", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--weight", type=int, default=750)
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--index", type=int, default=0)
    parser.add_argument("--max-rank", type=int, default=19000)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    joins = run_path(str(root / "check-octic-72226-joins.py"))
    cones = run_path(str(Path(__file__).with_name("scout-axis-cone.py")))
    grid = np.array(joins["POINTS"])
    points = grid[grid[:, 0] <= grid[:, 1]]
    row_index = {tuple(p): i for i, p in enumerate(points)}
    representative = np.array([row_index[tuple(sorted(p))] for p in grid])
    diagonal = points[:, 0] == points[:, 1]
    traces, trace_degrees = trace_tests(points)
    curves, curve_degrees = cones["curve_incidence"](grid, root / "octic-b17" / "conics6.json")
    data = joins, points, representative, diagonal, traces, trace_degrees, curves, curve_degrees
    output = []
    prospects = json.loads(args.cone.read_bytes())[args.index:args.index + args.limit]
    for prospect in prospects:
        approx = round((prospect["cost"] - 2 * sum(prospect["axis"])) * args.weight)
        for degree in range(approx - 3, approx + 4):
            goal = search(prospect, args.weight, degree, data)
            if goal is None or goal["need"] > args.max_rank:
                continue
            axis = goal["axis"]
            factors = {
                str([point for point in joins["POINTS"] if point[coord] == shift]): value
                for coord in range(2) for shift, value in enumerate(axis) if value
            }
            record = dict(row_multiplicities=goal["mu"], curve_exponents=factors, curve_degree=2 * sum(axis),
                          residual_degree=degree, column_degree=goal["degree"], rank=goal["need"],
                          symmetric_conditions=goal["need"], symmetric_monomials=((degree + 2) // 2) * ((degree + 3) // 2),
                          surjective=True, prime=2147483629)
            fixed = joins["jet_column_bounds"](record, newton_height=True)
            fixed += joins["row_constant"](goal["mu"], goal["corner"], joins["row_losses"]())
            cutoff = floor(fixed / Fraction(goal["gain_units"], joins["SCALE"])) + 1
            output.append(dict(prospective_cutoff=cutoff, **goal))
            print(f"{goal['corner']}: rank {goal['need']}, prospective cutoff {cutoff} bits.", flush=True)
        args.output.write_text(json.dumps(sorted(output, key=lambda x: x["prospective_cutoff"])) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
