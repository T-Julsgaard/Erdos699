"""Recheck archived pairwise, coincident and AP clauses at 72226.

Usage: python verification/octic-b23/check-archive-clauses.py W14 OUT.json
Only premises already covered by B22's content certificates are used.
"""

import argparse
import json
import runpy
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

from flint import arb


ROWS = {2: 2, 3: 1, 5: 1, 7: 0}
PAIRWISE = "pairwise_permuted_certificate.json"
COINCIDENT = (
    "additional_coincident_prime_triples_certificate.json",
    "coefficient_coincident_prime_triples_certificate.json",
    "coefficient_coincident_full_certificate.json",
)
AP = (
    "additional_ap_prime_triples_certificate.json",
    "additional_ap_fresh_contents_certificate.json",
    "additional_ap_content977_endpoints_certificate.json",
    "additional_ap_content312328_endpoints_certificate.json",
)


def load_b22(archive, height):
    checker = Path(__file__).resolve().parents[1] / "octic-b22" / "check-archived-edges.py"
    saved = sys.argv
    try:
        sys.argv = [str(checker), str(archive), str(height)]
        return runpy.run_path(str(checker))
    finally:
        sys.argv = saved


def read_edge(family, edge, factor):
    if family == PAIRWISE:
        p, q = edge["p"], edge["q"]
        if p not in ROWS or q not in ROWS or p == q:
            return None
        a, P, b, Q, pp, pq = edge["seed"]
        assert {p, q} == {pp, pq}
        sides = {pp: ("P", factor(P, (pp,))[pp]), pq: ("Q", factor(Q, (pq,))[pq])}
        return a, P, b, Q, sides, {p: edge["ap"], q: edge["aq"]}, None

    targets = {int(p): e for p, e in edge["targets"].items()}
    if len(targets) != 3 or not set(targets) <= ROWS.keys():
        return None
    middle = edge["middle_prime"] if family in AP else None
    single = middle if middle is not None else edge["singleton_prime"]
    others = sorted(ROWS[p] for p in targets if p != single)
    if middle is not None:
        if not (others[0] < ROWS[single] < others[1] and sum(others) == 2 * ROWS[single]):
            return None
    elif others[0] != others[1] or ROWS[single] == others[0]:
        return None

    P, Q = edge["P"], edge["Q"]
    left = {int(p): e for p, e in edge["left_seed"].items()}
    right = {int(p): e for p, e in edge["right_seed"].items()}
    assert not left.keys() & right.keys() and left.keys() | right.keys() == targets.keys()
    assert {single} in (set(left), set(right))
    assert factor(P, tuple(left)) == left and factor(Q, tuple(right)) == right
    sides = {**{p: ("P", e) for p, e in left.items()}, **{p: ("Q", e) for p, e in right.items()}}
    return edge.get("a", 1), P, edge.get("b", 1), Q, sides, targets, middle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--height-bits", type=int, default=72953120)
    args = parser.parse_args()
    b22 = load_b22(args.archive, args.height_bits)
    check_edge, factor = b22["check_edge"], b22["factor"]
    premises = {(s, Fraction(g), m) for s, g, m in b22["premises"]}
    records, count = [], Counter()
    log_2 = arb(2).log()
    height_log = args.height_bits * log_2

    for family in (PAIRWISE, *COINCIDENT, *AP):
        data = json.loads((args.archive / family).read_bytes())
        for index, edge in enumerate(data["edges"]):
            clause = read_edge(family, edge, factor)
            if clause is None:
                continue
            a, P, b, Q, sides, targets, middle = clause
            if family == PAIRWISE and len({ROWS[p] for p in sides}) == 1:
                # On a single row, u_p u_q >= n-1 >= n/2.
                if (10000 - sum(targets.values())) * height_log <= 10000 * log_2:
                    continue
            else:
                shape, rate, recorded = tuple(edge["shape"]), Fraction(edge["G"]), edge["M0"]
                if (shape, rate, recorded) not in premises:
                    count["missing content"] += 1
                    continue
                assert recorded == edge.get("content_M0", recorded)
                start = max(recorded, 2000)
                try:
                    _, _, bounds = check_edge(a, P, b, Q, sides, shape, rate, start, targets, height_log, middle)
                    assert bounds["Z"] > 0
                except AssertionError:
                    count["endpoint not certified"] += 1
                    continue
            assert all(0 <= target < 10000 for target in targets.values())
            records.append({"family": family, "index": index, "targets": targets})
            count[family] += 1

    args.output.write_text(json.dumps({"edges": records, "height_bits": args.height_bits}) + "\n", encoding="utf-8")
    print(f"{len(records)} archived clauses verified at 2^{args.height_bits}: {dict(count)}.")


if __name__ == "__main__":
    main()
