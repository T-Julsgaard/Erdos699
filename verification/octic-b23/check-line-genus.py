"""Verify the high-degree bounds from genus and weighted line intersections."""

import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent


def main():
    data = json.loads((HERE / "line-genus-certificates.json").read_bytes())
    obstructions = json.loads((HERE / "positive-line-obstructions.json").read_bytes())
    points = run_path(str(HERE.parent / "check-octic-72226-joins.py"))["POINTS"]
    lines = run_path(str(HERE / "check-positive-line-obstructions.py"))["line_supports"](points)
    scale = data["scale"]
    assert scale == obstructions["scale"]
    supports = list(map(tuple, data["supports"]))
    assert all(support in lines for support in supports)
    weights = {tuple(entry["corner"]): entry["weights"] for entry in obstructions["certificates"]}
    assert weights.keys() == {tuple(entry["corner"]) for entry in data["certificates"]}
    for entry in data["certificates"]:
        corner, cutoff, coefficients = entry["corner"], entry["cutoff"], entry["coefficients"]
        remaining = list(weights[tuple(corner)])
        assert cutoff > 1 and min(coefficients) >= 0
        for coefficient, support in zip(coefficients, supports, strict=True):
            for i in support:
                remaining[i] -= coefficient
        allowance = scale - sum(coefficients)
        total = sum(remaining)
        norm_squared = sum(weight * weight for weight in remaining)
        assert allowance > 0 and allowance**2 > norm_squared
        assert 2 * cutoff * allowance >= total

        def margin(degree):
            return (2 * degree * allowance - total)**2 - 4 * norm_squared * (degree**2 - 3 * degree + 11)

        assert margin(cutoff) > 0 and margin(cutoff + 1) >= margin(cutoff)
        start = cutoff - len(entry["genus_prices"])
        for degree, price in enumerate(entry["genus_prices"], start=start):
            assert price > 0
            upper = degree * sum(coefficients) + price * (degree - 1) * (degree - 2) // 2
            for t in range(8):
                # Each row has at most degree marginal contributions.
                gains = sorted((remaining[i] - price * j
                                for i, (x, y) in enumerate(points) if x + y == t
                                for j in range(degree - 1)), reverse=True)
                upper += sum(max(0, gain) for gain in gains[:degree])
            assert upper <= degree * scale
        print(f"{corner}: all irreducible factors of degree >= {start} satisfy the weight bound.")


if __name__ == "__main__":
    main()
