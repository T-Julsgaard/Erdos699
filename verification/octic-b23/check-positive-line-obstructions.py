"""Verify point weights ruling out positive-line and symmetric-jet columns."""

import json
from itertools import combinations
from pathlib import Path
from runpy import run_path


def positive_line_supports(points):
    supports = set()
    for (x, y), (u, v) in combinations(points, 2):
        a, b = v - y, x - u
        if a * b >= 0:
            constant = a * x + b * y
            support = tuple(i for i, (s, t) in enumerate(points) if a * s + b * t == constant)
            supports.add(support)
    return supports


def symmetric_dimension(degree):
    return ((degree + 2) // 2) * ((degree + 3) // 2)


def jet_conditions(order, diagonal):
    return (order + 1)**2 // 4 if diagonal else order * (order + 1) // 2


def finite_check(points, weights, scale, last_degree):
    capacity = symmetric_dimension(last_degree)
    best = [0] * (capacity + 1)
    for (x, y), weight in zip(points, weights):
        if x > y:
            continue
        diagonal = x == y
        next_best = best.copy()
        for order in range(1, last_degree + 2):
            conditions = jet_conditions(order, diagonal)
            if conditions > capacity:
                break
            value = order * weight * (1 if diagonal else 2)
            for k in range(conditions, capacity + 1):
                next_best[k] = max(next_best[k], best[k - conditions] + value)
        best = next_best
    for degree in range(last_degree + 1):
        assert best[symmetric_dimension(degree)] <= (degree + 1) * scale


def main():
    path = Path(__file__).resolve().parent
    joins = run_path(str(path.parent / "check-octic-72226-joins.py"))
    data = json.loads((path / "positive-line-obstructions.json").read_bytes())
    scale = data["scale"]
    points = joins["POINTS"]
    indices = {point: i for i, point in enumerate(points)}
    supports = positive_line_supports(points)
    for certificate in data["certificates"]:
        corner, weights = certificate["corner"], certificate["weights"]
        assert len(weights) == len(points) and all(0 <= weight <= scale for weight in weights)
        assert all(weight == weights[indices[y, x]] for (x, y), weight in zip(points, weights))
        capacities = joins["row_capacities"](corner)
        for t, capacity in enumerate(capacities):
            row_weight = sum(w for (x, y), w in zip(points, weights) if x + y == t)
            assert row_weight * joins["SCALE"] == capacity * scale
        assert all(sum(weights[i] for i in line) <= scale for line in supports)
        norm_squared = sum(weight * weight for weight in weights)
        assert norm_squared < scale**2
        degree = 0
        while (degree + 2)**2 * norm_squared > (degree + 1)**2 * scale**2:
            degree += 1
        if degree:
            finite_check(points, weights, scale, degree - 1)
        print(f"{corner}: {len(supports)} line supports, finite checks below degree {degree}, norm bound above.")


if __name__ == "__main__":
    main()
