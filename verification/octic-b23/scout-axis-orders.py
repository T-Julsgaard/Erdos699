"""Round axis-cone prospects and screen the resulting integer orders.

Usage: python verification/octic-b23/scout-axis-orders.py CONE.json OUT.json
The integer gain, trace tests and conditional height do not imply surjectivity.
Run check-axis-jet.py on a selected output record to check the rank.
"""

import argparse
import json
from fractions import Fraction
from math import floor, isqrt
from pathlib import Path
from runpy import run_path

import numpy as np


def monomials(degree):
    return np.maximum((degree + 2) // 2, 0) * np.maximum((degree + 3) // 2, 0)


def jet_counts(orders, diagonal):
    return np.where(diagonal, (orders + 1)**2 // 4, orders * (orders + 1) // 2).sum(axis=-1)


def orders_at(points, orders):
    row, axis = orders[:8], orders[8:]
    return np.maximum(0, row[points[:, 0] + points[:, 1]] - axis[points[:, 0]] - axis[points[:, 1]])


def trace_tests(points):
    x, y = points.T
    increments = [[int(a == k) + int(b == k) for a, b in points] for k in range(8)]
    increments.extend((x + y == k).astype(int).tolist() for k in range(8))
    masks = (np.arange(1 << 16)[:, None] >> np.arange(16)) & 1
    return masks @ np.asarray(increments), masks @ np.repeat([2, 1], 8)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cone", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--height-bits", type=int, default=72953120)
    parser.add_argument("--maximum-rank", type=int, default=19000)
    parser.add_argument("--limit", type=int, default=35)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    joins = run_path(str(root / "check-octic-72226-joins.py"))
    scouts = run_path(str(Path(__file__).with_name("scout-axis-cone.py")))
    points = np.asarray(joins["POINTS"])
    representative = points[:, 0] <= points[:, 1]
    symmetric_points = points[representative]
    diagonal = symmetric_points[:, 0] == symmetric_points[:, 1]
    traces, trace_degrees = trace_tests(symmetric_points)
    curves, curve_degrees = scouts["curve_incidence"](points, root / "octic-b17" / "conics6.json")
    curve_degrees = curve_degrees.astype(int)
    losses = joins["row_losses"]()
    scale = joins["SCALE"]
    solutions = json.loads(args.cone.read_bytes())
    winners = []

    for prospect in solutions[:args.limit]:
        corner = prospect["corner"]
        capacities = np.asarray(joins["row_capacities"](corner))
        direction = np.asarray(prospect["mu"] + prospect["axis"])

        def evaluate(candidate):
            full = orders_at(points, candidate)
            residual = full[representative]
            count = int(jet_counts(residual, diagonal))
            degree = max(isqrt(4 * count) - 3, 0)
            while monomials(degree) < count:
                degree += 1
            curve_load = curves @ full
            degree = max(degree, int(((curve_load + curve_degrees - 2) // curve_degrees).max()))
            gain = capacities @ candidate[:8] - scale * (2 * candidate[8:].sum() + degree + 1)
            return int(gain), degree, count, residual

        best = None
        for weight in range(375, 901, 25):
            row_orders = np.rint(direction * weight).astype(int)
            result = evaluate(row_orders)
            if result[2] > args.maximum_rank + 1200:
                break
            improved = True
            while improved:
                improved = False
                for i in np.flatnonzero(direction > 1e-6):
                    for delta in (1, -1, 2, -2):
                        adjusted = row_orders.copy()
                        adjusted[i] += delta
                        if adjusted[i] < 0:
                            continue
                        trial = evaluate(adjusted)
                        if trial[0] > result[0]:
                            row_orders, result, improved = adjusted, trial, True
            gain, degree, count, residual = result
            if gain <= 0 or count > args.maximum_rank:
                continue
            mu, axis = row_orders[:8].tolist(), row_orders[8:].tolist()
            factors = {
                str([point for point in joins["POINTS"] if point[coord] == shift]): value
                for coord in range(2) for shift, value in enumerate(axis) if value
            }
            for slack in (0, 1):
                gap = gain - scale * slack
                if gap <= 0:
                    break
                D = degree + slack
                N = 2 * sum(axis) + D + 1
                remaining = jet_counts(np.maximum(0, residual - traces), diagonal)
                if (monomials(D) - monomials(D - trace_degrees) < count - remaining).any():
                    continue
                record = dict(row_multiplicities=mu, curve_exponents=factors, curve_degree=2 * sum(axis),
                              residual_degree=D, column_degree=N, rank=count, symmetric_conditions=count,
                              symmetric_monomials=int(monomials(D)), surjective=True, prime=2147483629)
                bits = joins["jet_column_bounds"](record) + joins["row_constant"](mu, corner, losses)
                cutoff = floor(bits / Fraction(gap, scale)) + 1
                if cutoff <= args.height_bits and (best is None or cutoff < best[0]):
                    goal = dict(corner=corner, mu=mu, axis=axis, residual_degree=D,
                                degree=N, need=count, gain_units=gap)
                    best = cutoff, goal
        if best:
            cutoff, goal = best
            winners.append(dict(prospective_cutoff=cutoff, **goal))
            print(f"{corner}: rank {goal['need']}, prospective cutoff {cutoff} bits.", flush=True)
    winners.sort(key=lambda result: result["prospective_cutoff"])
    args.output.write_text(json.dumps(winners) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
