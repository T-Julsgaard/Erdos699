"""Verify exact gaps and height joins of the retained 72226 polynomial witnesses.

Usage: python verification/check-octic-72226-joins.py W14 FRONTIER.json
FRONTIER.json is emitted by check-octic-72226-branches.py. This checks the
stated corner witnesses. For a virtual pencil, its existence, coefficient
bound and nonvanishing are the hypotheses recorded in the archive.
"""

import argparse
import ast
import hashlib
import json
from functools import cache
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, floor, prod
from pathlib import Path


SCREEN_DIGEST = "42e504ccf8b046cae9b1a9df163e3c263d3dc8a04b256886d011d2a7bd2d154f"
PRIMES = (2, 3, 5, 7)
MODULI = (8, 9, 25, 49)
ROWS = (2, 1, 1, 0)
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
SCALE = 10000


def prime_part(value, prime):
    part = 1
    while value % prime == 0:
        value //= prime
        part *= prime
    return part


def row_losses():
    assert tuple(72226 % m for m in MODULI) == ROWS
    losses = []
    for t in range(8):
        fixed_parts = [prime_part(abs(t - r), p) for p, r in zip(PRIMES, ROWS) if t != r]
        # A row with no selected prime also uses n-t >= n/2.
        losses.append((prod(fixed_parts) - 1).bit_length() + (t not in ROWS))
    return losses


def row_capacities(corner):
    return [
        max(0, SCALE - sum(SCALE - e for r, e in zip(ROWS, corner) if r == t))
        for t in range(8)
    ]


def explicit_orders(column):
    if "conic" in column:
        a, b, c, d, e, f = column["conic"]
        if (a, b, c) == (0, 1, 0):
            s, u = -e, -d
            assert 0 <= s <= 7 and 0 <= u <= 7 and s * u == f
        else:
            assert (a, b, c, d) == (0, 0, 1, 0) or (a, b, c, e) == (1, 0, 0, 0), column
            linear = e if c else d
            s, u = next((s, u) for s, u in combinations_with_replacement(range(8), 2)
                        if s + u == -linear and s * u == f)
        assert column["degree"] == 4
        return [(x == s) + (x == u) + (y == s) + (y == u) for x, y in POINTS]

    terms = {(x, y): value for x, y, value in column["poly"]}
    for s in range(8):
        for x_degree, y_degree in ((1, 0), (0, 1), (1, 1)):
            factors = {(x_degree, y_degree): 1}
            if s:
                factors[0, 0] = (-s) ** (x_degree + y_degree)
                if x_degree and y_degree:
                    factors[1, 0] = factors[0, 1] = -s
            if factors == terms:
                assert column["degree"] == x_degree + y_degree
                return [x_degree * (x == s) + y_degree * (y == s) for x, y in POINTS]
    raise ValueError(f"Unknown explicit column: {column}")


def column_bounds(column):
    degree = column["degree"]
    if column.get("virtual_block"):
        source = column["pair_source"]
        assert source["degree"] == degree
        if "point_requirements" in source:
            orders = {(x, y): order for x, y, order in source["point_requirements"]}
            recorded = [orders[x, y] for x, y in POINTS]
        else:
            recorded = [source["mu"][x + y] for x, y in POINTS]
        assert recorded == column["cover"]
        geometry = source["geometry"]
        monomials = (degree + 1) * (degree + 2) // 2
        # Each coefficient is bounded by the recorded height.
        bound = geometry["height_bits"] + (monomials - 1).bit_length()
        return bound, geometry["nonzero_for_n_ge_2_power"]

    orders = explicit_orders(column)
    assert all(proved >= required for proved, required in zip(orders, column["cover"], strict=True))
    # Each recognized column is a product of |X-s| and |Y-s| with 0 <= s <= 7.
    # For 9 <= j <= n-j these factors are positive and at most n.
    return 0, 4


def replayed_column_bounds(columns, directory):
    """Bind the B22 pencil certificates to the matching B23 interpolation data."""
    inventory = json.loads((directory / "pencils.json").read_bytes())
    records = json.loads((directory / "certified-pencils.json").read_bytes())
    bounds = {}
    for certificate in records:
        source = inventory[certificate["pencil"]]
        index = certificate["column"]
        column = columns[index]
        assert column["virtual_block"] and index == source["column"]
        proof = column["pair_source"]
        requirements = proof.get("point_requirements", proof.get("mu"))
        assert proof["file"] == source["file"] and proof["sha256"] == source["sha256"]
        assert requirements == source["requirements"]
        assert certificate["degree"] == source["degree"] == column["degree"]
        assert certificate["multiplicities_checked"] and certificate["modp_check"]["coprime"]
        assert certificate["nonzero_for_n_ge_2_power"] >= 5
        column_bounds(column)  # Check the column's cover against the requirements.
        monomials = (column["degree"] + 1) * (column["degree"] + 2) // 2
        bits = certificate["member_height_bits"] + (monomials - 1).bit_length()
        bounds[index] = bits, certificate["nonzero_for_n_ge_2_power"]

    for index, column in enumerate(columns):
        if not column.get("virtual_block") and column.get("unconditionally_nonzero"):
            try:
                bounds[index] = column_bounds(column)
            except (AssertionError, KeyError, StopIteration, ValueError):
                # This strict mode uses only explicit columns whose coordinate
                # factors and advertised orders can be checked directly.
                continue
    return bounds


def newton_minor_bits(points, degree, rank):
    # B_a(X) = product_{i<a} (X-anchors[i mod 4]). Sum the absolute Taylor
    # coefficients at each point before applying the column Hadamard bound.
    anchors = (0, 7, 2, 5)
    products = []
    for x in range(8):
        values = [1]
        for i in range(degree):
            values.append(values[-1] * (abs(x - anchors[i % len(anchors)]) + 1))
        products.append(values)
    column_bits = []
    for total in range(degree + 1):
        for a in range(total // 2 + 1):
            b = total - a
            norm = sum(products[x][a] * products[y][b] for x, y in points)
            if a != b:
                norm += sum(products[x][b] * products[y][a] for x, y in points)
            column_bits.append((norm - 1).bit_length())
    return sum(sorted(column_bits, reverse=True)[:rank])


def jet_column_bounds(column, newton_height=False):
    """Bound the lifted family from a recorded surjective symmetric jet map."""
    assert column["surjective"] and column["rank"] == column["symmetric_conditions"]
    lines = {
        frozenset(point for point in POINTS if point[axis] == shift): (axis, shift)
        for axis in range(2) for shift in range(8)
    }
    factors = {
        lines[frozenset(ast.literal_eval(points))]: exponent
        for points, exponent in column["curve_exponents"].items()
    }
    assert all(v >= 0 and factors.get((1 - axis, shift)) == v
               for (axis, shift), v in factors.items())
    multiplicities = column["row_multiplicities"]
    degree = column["residual_degree"] + 1
    rank = column["rank"]
    assert sum(factors.values()) == column["curve_degree"]
    assert degree + column["curve_degree"] == column["column_degree"]

    counted = 0
    row_bits = 0
    used_points = []
    for x, y in POINTS:
        if x > y:
            continue
        order = max(0, multiplicities[x + y] - factors.get((0, x), 0) - factors.get((1, y), 0))
        assert order <= degree + 1
        if order:
            used_points.append((x, y))
        point_size = max(x, y)
        for k in range(order):
            jets = k + 1 if x < y else k // 2 + 1
            counted += jets
            # Vandermonde bounds the product of the two binomial factors
            # by comb(degree, k). At the origin only coefficient terms survive.
            term_bound = comb(degree, k) * point_size**(degree - k) if point_size else 1
            row_bits += jets * (1 + (term_bound - 1).bit_length())
    assert counted == rank
    # A square minor has rank many entries per row. Cramer's rule lifts a
    # basis under multiplication by X+Y. Three extra bits absorb the sums
    # of at most three determinants and the original shifted coefficient.
    determinant = row_bits + rank * (((rank - 1).bit_length() + 1) // 2)
    monomials = (degree + 1) * (degree + 2) // 2
    coefficient_bits = determinant + 3
    if newton_height:
        # Multiplication by X+Y uses XB_a = B_{a+1} + anchor_a B_a.
        # Five bits cover the coefficients of this recurrence and subtraction
        # of the Cramer numerator. Each shifted factor is bounded by n.
        coefficient_bits = min(coefficient_bits, newton_minor_bits(used_points, degree, rank) + 5)
    return coefficient_bits + (monomials - 1).bit_length()


def row_constant(mu, corner, losses):
    fixed = sum(order * loss for order, loss in zip(mu, losses))
    # The inherited cofactor frontiers use u_p >= (n/200)^e_p.
    return fixed + 8 * sum(mu[r] * Fraction(e, SCALE) for r, e in zip(ROWS, corner))


def check_recorded_jets(directory, corners, losses, height, newton_height=False):
    columns = [json.loads(path.read_bytes()) for path in sorted(directory.glob("*.json"))]
    data = [(c["row_multiplicities"], c["column_degree"], jet_column_bounds(c, newton_height)) for c in columns]
    thresholds = {}
    for entry in corners:
        corner = entry["corner"]
        caps = row_capacities(corner)
        cutoffs = []
        for mu, degree, bits in data:
            gap = Fraction(sum(m * c for m, c in zip(mu, caps)), SCALE) - degree
            if gap > 0:
                cutoffs.append(floor((bits + row_constant(mu, corner, losses)) / gap) + 1)
        if cutoffs:
            thresholds[tuple(corner)] = min(cutoffs)
    joined = sum(cutoff <= height for cutoff in thresholds.values())
    print(f"Recorded jets: {len(thresholds)} positive gaps among {len(corners)} open corners, "
          f"{joined} height joins at 2^{height}.")
    return thresholds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("frontier", type=Path)
    parser.add_argument("--height-bits", type=int, default=6957362)
    parser.add_argument("--jet-columns", type=Path, action="append", default=[],
                        help="check the open corners using recorded jet columns, in the order given")
    parser.add_argument("--newton-jet-height", action="store_true", help="use the additional Newton-basis height bound")
    parser.add_argument("--open-output", type=Path, help="write the remaining open corners after all height checks")
    parser.add_argument("--certified-pencils", type=Path, help="use only replayed B22 pencils and verified explicit factors")
    args = parser.parse_args()

    raw = (args.archive / "own/i8_screen_new2110.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SCREEN_DIGEST
    columns = json.loads(raw)["columns"]
    losses = row_losses()
    replayed = replayed_column_bounds(columns, args.certified_pencils) if args.certified_pencils else None

    @cache
    def bounds(index):
        return column_bounds(columns[index]) if replayed is None else replayed[index]

    frontier = json.loads(args.frontier.read_bytes())
    witnesses = frontier["certificates"]
    thresholds = []
    explicit = 0
    for witness in witnesses:
        weights = [(i, Fraction(w)) for i, w in witness["weights"]]
        assert all(w > 0 for _, w in weights)
        cover = [sum(w * columns[i]["cover"][k] for i, w in weights)
                 for k in range(len(POINTS))]
        mu = [min(cover[t * (t + 1) // 2:(t + 1) * (t + 2) // 2]) for t in range(8)]
        caps = row_capacities(witness["corner"])
        gap = sum(order * Fraction(cap, SCALE) for order, cap in zip(mu, caps))
        gap -= sum(w * columns[i]["degree"] for i, w in weights)
        assert gap > 0 and gap / sum(mu) == Fraction(witness["gap"])
        constant = row_constant(mu, witness["corner"], losses)
        constant += sum(w * bounds(i)[0] for i, w in weights)
        nonzero = max(bounds(i)[1] for i, _ in weights)
        thresholds.append(max(4, nonzero, floor(constant / gap) + 1))
        explicit += all(not columns[i].get("virtual_block") for i, _ in weights)

    maximum = max(thresholds, default=0)
    joined = sum(t <= args.height_bits for t in thresholds)
    print(f"Checked {len(witnesses)} positive gaps, including {explicit} with explicit columns only.")
    print(f"At 2^{args.height_bits}: {joined} height joins, maximum cutoff 2^{maximum}.")
    open_corners = frontier["open_corners"] + [{"corner": witness["corner"]}
                                            for witness, cutoff in zip(witnesses, thresholds)
                                            if cutoff > args.height_bits]
    for directory in args.jet_columns:
        jet_cutoffs = check_recorded_jets(directory, open_corners, losses, args.height_bits, args.newton_jet_height)
        open_corners = [entry for entry in open_corners
                        if jet_cutoffs.get(tuple(entry["corner"]), args.height_bits + 1) > args.height_bits]
    if args.open_output:
        args.open_output.write_text(json.dumps({"open_corners": open_corners}) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
