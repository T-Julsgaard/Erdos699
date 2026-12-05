"""Bounded floating-point scout for coefficient seeds at the hard 72226 corner.

Usage: python verification/check-octic-72226-coefficient-scout.py PATH
PATH is the w14 directory from Chhoda's archive. Requires NumPy.
"""

import argparse
import json
from itertools import product
from math import gcd, log
from pathlib import Path
from runpy import run_path

import numpy as np


TARGETS = {2: 4853, 3: 4382, 5: 6612, 7: 490}


def smooth_products(primes):
    powers = [[prime**exponent for exponent in range(1 + int(log(10**7) / log(prime)))] for prime in primes]
    return sorted({p * q for p, q in product(*powers) if 1 < p * q < 10**7})


def coefficient_seeds():
    for centre, outer in product(smooth_products((3, 5)), smooth_products((2, 7))):
        for p, q in ((centre, outer), (outer, centre)):
            for a in range(1, 13):
                low = max(1, (a * p - 12 + q - 1) // q)
                high = min(12, (a * p - 1) // q)
                for b in range(low, high + 1):
                    if max(a, b) > 1 and gcd(a, b) == 1:
                        yield a, p, b, q, a * p - b * q


def scout():
    helper = run_path(str(Path(__file__).with_name("check-octic-72226-envelope.py")))
    mode = helper["mode_log"]
    shapes = np.array([(c, d, e) for c in range(2, 33) for d in range(1, c) for e in range(1, 2 * c + 1)]).T
    c, d, e = shapes
    total, b_part = c + e, c - d
    parts = np.array([e, b_part, d])
    content = helper["finite_content"](total, parts)
    entropy = total * np.log(total) - (parts * np.log(parts)).sum(axis=0)
    h = total - d
    height_log = 1_000_000 * log(2)
    ranked = []
    seeds = list(coefficient_seeds())
    for a, p, b, q, gap in seeds:
        eta = gap / (a * p)
        left_rate, right_rate = h * log(p), c * log(q)
        q_log = entropy + mode(b_part, d, e, total, 1 - eta)
        e_log = entropy + mode(e, d, b_part, total, eta)
        omega = left_rate - c * log(b) - e * log(a * p) - q_log + content
        z = right_rate + left_rate - b_part * log(a * p) - (e + d) * log(gap) - e_log + content
        viable = (omega > 0) & (z > left_rate) & (z > right_rate) & (2001 * z < 2 * height_log)
        if not viable.any():
            continue
        left, right = helper["small_prime_powers"](p), helper["small_prime_powers"](q)
        margins = [1 - (1 if prime in (3, 5) else 2) * log(prime) *
                   (h[viable] * left[prime] if prime in left else c[viable] * right[prime]) / z[viable] - TARGETS[prime] / 10000
                   for prime in left.keys() | right.keys()]
        scores = np.min(margins, axis=0)
        best = int(scores.argmax())
        ranked.append((float(scores[best]), (a, p, b, q, gap), shapes[:, viable][:, best].tolist()))
    assert ranked
    print(f"Coefficient scout: {len(seeds)} seeds, {shapes.shape[1]} shapes per seed, {len(ranked)} viable seeds.")
    print(f"Best numerical margin, seed and shape: {max(ranked)}")


def archived_targets(archive):
    data = json.loads((archive / "coefficient_fourprime_certificate.json").read_bytes())
    matching = []
    for index, edge in enumerate(data["edges"]):
        if {tuple(part) for part in edge["partition"]} != {(2, 7), (3, 5)}:
            continue
        targets = {int(p): (10000 + value) // 2 - 1 if int(p) in (3, 5) else value
                   for p, value in edge["targets"].items()}
        margin = min(value - TARGETS[p] for p, value in targets.items())
        matching.append((margin, index, targets))
    print(f"Archived matches: {len(matching)}. Best margin in 1/10000 units, edge index and targets: {max(matching)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    archived_targets(args.archive)
    scout()
