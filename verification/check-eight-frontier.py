"""Replay the octic scalar frontier and optional directed and modular checks."""

import argparse
import json
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path


PRIMES = (2, 3, 5, 7)
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
LOG64 = (64, 102, 149, 180)


def read(directory, name):
    return json.loads((directory / f"{name}.json").read_bytes())


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def row_capacities(positions, exponents):
    return [max(0, 1 - sum(1 - e for r, e in zip(positions, exponents) if r == t))
            for t in range(8)]


def frontier(vectors):
    kept = []
    for candidate in sorted(set(vectors)):
        if not any(all(a <= b for a, b in zip(member, candidate)) for member in kept):
            kept.append(candidate)
    return set(kept)


def scalar_checks(directory):
    base = read(directory, "i8_frontier_base20826")
    edge = read(directory, "i8_edges_20826_cert")["edges"][0]
    certificate = read(directory, "i8_cert20826_certificate")
    comparison = read(directory, "i8_screen_n67376all")["results"][0]
    assert tuple(certificate["primes"]) == PRIMES
    assert [tuple(p) for p in certificate["points"]] == POINTS
    assert tuple(base["rows"]) == (2, 0, 1, 1)
    assert tuple(comparison["rows"]) == (0, 2, 1, 1)
    assert {int(p): v for p, v in edge["targets"].items()} == {2: 4674, 3: 1560, 7: 2524}
    for n, positions in [(20826, base["rows"]), (67376, comparison["rows"])]:
        assert [n % p for p in (8, 9, 25, 49)] == positions
    for p, exponent in zip(PRIMES, LOG64):
        assert 2 ** (exponent - 1) < p ** 64 <= 2 ** exponent

    branches = []
    changed = 0
    for vector in base["frontier"]:
        applicable = [(PRIMES.index(int(p)), amount) for p, amount in edge["targets"].items()]
        if any(vector[k] >= amount for k, amount in applicable):
            branches.append(tuple(vector))
            continue
        changed += 1
        for k, amount in applicable:
            branch = vector.copy()
            branch[k] = amount
            branches.append(tuple(branch))
    revised = frontier(branches)
    assert changed == 17 and len(revised) == 948
    assert revised == {tuple(v) for v in certificate["frontier_by_rows"][0]["frontier"]}

    columns = certificate["columns"]
    bounds = certificate["polynomial_bounds"]
    group = certificate["new_proved_rows"][0]
    assert group["rows"] == base["rows"]
    assert len(group["tail"]) == len(revised)
    assert {tuple(Q(d) * 10000 for d in rec["deficits"]) for rec in group["tail"]} == revised
    assert Q(certificate["cofactor_constant_bits"]) == 8
    assert Q(certificate["geometry_constant_bits"]) == Q(1, 1000)
    max_cutoff = 0
    for record in group["tail"]:
        exponents = list(map(Q, record["deficits"]))
        mu = list(map(Q, record["mu"]))
        weighted = [(i, Q(w)) for i, w in record["weights"]]
        assert len(mu) == 8 and min(mu) >= 0 and sum(mu) == 1
        assert len({i for i, _ in weighted}) == len(weighted)
        assert all(w > 0 and columns[i]["unconditionally_nonzero"] for i, w in weighted)
        assert not record["arithmetic_nonvanishing"]
        for k, (x, y) in enumerate(POINTS):
            assert sum(w * columns[i]["cover"][k] for i, w in weighted) >= mu[x + y]
        cap = row_capacities(group["rows"], exponents)
        degree = sum(w * columns[i]["degree"] for i, w in weighted)
        gap = sum(m * v for m, v in zip(mu, cap)) - degree
        constant = Q(1, 1000) + sum(w * Q(bounds[i]["bound_bits"]) for i, w in weighted)
        constant += sum(mu[t] * valuation(abs(t - r), p) * Q(bits, 64)
                        for p, r, bits in zip(PRIMES, group["rows"], LOG64)
                        for t in range(8) if t != r)
        constant += 8 * sum(mu[r] * e for r, e in zip(group["rows"], exponents))
        nonzero_cutoff = max([40] + [columns[i].get("virtual_nonvanishing_bits", 0)
                                    for i, _ in weighted])
        assert gap == Q(record["delta"]) > 0 and constant == Q(record["constant_bits"])
        assert nonzero_cutoff == record["nonvanishing_cutoff_bits"] <= record["b"] <= 1698583
        assert record["b"] * gap >= constant
        max_cutoff = max(max_cutoff, record["b"])

        if tuple(e * 10000 for e in exponents) == (3365, 1457, 8516, 2524):
            predecessor = exponents.copy()
            predecessor[3] = Q(1530, 10000)
            lost = gap - mu[1] * (cap[1] - row_capacities(group["rows"], predecessor)[1])
            assert gap == Q(20661, 1840000) and lost == Q(-10579, 5520000)
            print(f"Selected weighted gap changes from {lost} to {gap}")
    assert max_cutoff == certificate["maximum_tail_polynomial_bits"] == 297923

    bad = comparison["bad"]
    assert len(bad) == 58 and all(v[0] == 47 and 4129 <= v[1] <= 5194 for v in bad)
    assert len(comparison["frontier"]) == len(comparison["primal_ids"]) + len(bad) == 19335
    assert all(v[1] >= 1560 for v in bad)
    branches = [(47, 5699), (99, 5599), (199, 5199), (499, 0)]
    counts = []
    positive_sets = []
    for x, y in branches:
        gains = [10 * max(v[0], x) + 8 * max(v[1], y) + 9 * max(0, v[2] + v[3] - 10000)
                 - 50000 for v in bad]
        positives = [g for g in gains if g > 0]
        positive_sets.append({i for i, g in enumerate(gains) if g > 0})
        counts.append(len(positives))
        print(f"67376 branch ({x},{y})/10000: {len(positives)} positive gaps, "
              f"min positive {Q(min(positives), 10000) if positives else None}")
    assert counts == [26, 26, 26, 0]
    assert positive_sets[0] == positive_sets[1] == positive_sets[2]
    assert 50000 - 8 * 4129 == 16968
    assert 50000 - 8 * 4129 - 9 * 1117 == 6915
    print("948 retained scalar records checked, with 58 unresolved lower corners compared")


def beta_block(a, b, c, r):
    return sum(Q(comb(c, j) * factorial(a) * factorial(b + j), factorial(a + b + j + 1))
               * (1 - r) ** (c - j) * r ** j for j in range(c + 1))


def pade_endpoint(directory):
    from flint import arb, ctx

    ctx.prec = 384

    def A(x):
        x = Q(x)
        return arb(x.numerator) / x.denominator

    edge = read(directory, "i8_edges_20826_cert")["edges"][0]
    content = read(directory, "root_product_content_8859")
    content_replay = read(directory, "audit_root_product_content_8859")
    assert content["status"].startswith("PASS") and content_replay["status"].startswith("PASS")
    assert content["shape"] == content_replay["shape"] == edge["shape"] == [88, 59, 59]
    G = Q(edge["G"])
    assert Q(content["G"]) == Q(content_replay["gamma"]) == G == Q(551, 20)
    M = edge["M0"]
    assert M == content["M0"] == content_replay["M0"] == 2000 and M >= 2 * content["T"]
    assert Q(str(content_replay["minimum_finite_rate"])) > G
    c, d, e = edge["shape"]
    S, h = c + e, c + e - d
    x, y, z = e, c - d, d
    P, R = edge["P"], edge["Q"]
    assert (P, R) == (7, 6)
    eta = Q(P - R, P)
    height_log = 1_000_000 * A(2).log()
    entropy = S * A(S).log() - sum(t * A(t).log() for t in (x, y, z))

    def mode(a, b, ratio):
        r = A(ratio)
        K = a * (1 + r) + z + b * r
        m = (K - (K * K - 4 * r * S * a).sqrt()) / (2 * r * S)
        assert 0 < m < 1
        return m ** a * (1 - m) ** z * (1 - r * m) ** b

    qb = mode(y, x, 1 - eta)
    eb = mode(x, y, eta)
    leading = A(Q(S, x * y * z)).sqrt() * A(Q(1, 12 * S)).exp() / (2 * arb.pi())
    denominator_constants = []
    remainder_constants = []
    for shift in (0, 1):
        coefficient = A(y if shift == 0 else Q(x * z, S))
        denominator_constants.append(coefficient * leading *
                                     A(beta_block(y + shift - 1, z - shift, x - shift, 1 - eta)) /
                                     qb / P ** shift)
        remainder_constants.append(coefficient * leading *
                                   A(beta_block(x - shift, z - shift, y + shift - 1, eta)) /
                                   eb * A(P) ** (shift - 1))
    KB, KE = max(denominator_constants), max(remainder_constants)
    omega = (h - e) * A(P).log() - entropy - qb.log() + A(G)
    Z = c * A(R).log() + (h - y) * A(P).log() - entropy - eb.log() + A(G)
    kappa = 1 / (4 * KE)
    assert omega > 0 and Z > 0 and M * omega > (20000 * KB).log()
    assert 2 * height_log > (M + 1) * Z
    for p in (2, 3, 7):
        slope = (h if p == 7 else c) * A(p).log()
        ordinary = int(edge["detail"][str(p)]["ordinary_target"])
        transformed = int(edge["targets"][str(p)])
        if p == 7:
            assert ordinary == -4949 and transformed == 2524
            slack = Q(10000 + ordinary, 20000) - Q(transformed, 10000)
            assert 2 * slack * 1_010_000 > 1
        else:
            assert ordinary == transformed
        target = A(Q(ordinary, 10000))
        tau = 1 - 2 * slope / Z
        loss = slope * (1 - kappa.log() / Z)
        large = (tau - target) * height_log - max(A(0), loss) - A(2).log()
        small = (1 - target) * height_log - slope * (M + 1) - A(2).log()
        assert large > 0 and small > 0
    print("384-bit 7/6 endpoint checks passed using the archived content premise")


def replay_rank():
    from flint import nmod_mat

    prime = 251
    degree = 84
    m = [102, 81, 73, 56, 56, 46, 40, 33]
    h = [39, 29, 21, 10, 0, 0, 0, 0]
    monomials = [(a, b) for a in range(degree + 1)
                 for b in range(min(a, degree - a) + 1)]
    jets = []
    for x, y in POINTS:
        if x > y:
            continue
        order = m[x + y] - h[x] - h[y]
        jets.extend((x, y, u, v) for u in range(order) for v in range(order - u)
                    if x < y or u <= v)
    ncols = len(monomials)
    assert (len(jets), ncols) == (1845, 1849)
    shifts = [[[comb(k, r) * pow(x, k - r, prime) % prime if k >= r else 0
                for k in range(degree + 1)] for r in range(degree + 1)]
              for x in range(8)]
    rows = []
    for x, y, u, v in jets:
        ax, ay = shifts[x][u], shifts[y][v]
        rows.append([(ax[a] * ay[b] + (ax[b] * ay[a] if a != b else 0)) % prime
                     for a, b in monomials])
    assert nmod_mat(rows, prime).rank() == 1845
    assert sum(m) - 283 - Q(7, 10) * (81 + 56 + 102) == Q(367, 10)
    print("Index-eight selected-overlap jet matrix: rank 1845 modulo 251")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_directory", type=Path, nargs="?")
    parser.add_argument("--pade", action="store_true")
    parser.add_argument("--rank", action="store_true")
    args = parser.parse_args()
    if args.archive_directory is not None:
        scalar_checks(args.archive_directory)
    if args.pade:
        assert args.archive_directory is not None
        pade_endpoint(args.archive_directory)
    if args.rank:
        replay_rank()
