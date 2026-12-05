"""Match B11 edges to content certificates and recheck their raised starts.

The inputs are the directed edge file from check-octic-72226-envelope.py and
one or more replayed content-certificate.py results. --pending writes one
content job per uncovered shape, using the largest required rate and earliest
start for that shape. --priority writes one content job for each uncovered
maximal target vector with an unmatched edge. --retained writes the edges that
pass at the given height in the input format of check-octic-72226-branches.py.
--retarget raises the retained mesh targets using the certified cutoff and
tries larger rates supplied by certificates for the same shape.
"""

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import floor
from pathlib import Path

from flint import arb, ctx

from octic_squarecentre import PRIMES, content_premise, endpoint, factor


CENTRE = {3, 5}
ABSENT = 10001


def read_json(path):
    return json.loads(path.read_bytes())


def certified_starts(paths):
    by_shape = defaultdict(list)
    for path in paths:
        for result in read_json(path)["results"]:
            if result["status"] == "PASS":
                rate = Fraction(result["G"])
                by_shape[tuple(result["shape"])].append((rate, result["M0_certified"]))
    return by_shape


def passes(edge, bounds, start, height_log):
    if not (bounds.omega > 0 and bounds.z > 0):
        return False
    if not (start * bounds.omega > bounds.log_large_bound and 2 * height_log > (start + 1) * bounds.z):
        return False
    for prime_text, target in edge["targets"].items():
        prime = int(prime_text)
        ordinary = 2 * target - 9998 if prime in CENTRE else target
        margin, small = bounds.target_margins(prime, ordinary, start, height_log)
        if not (margin > 0 and small > 0):
            return False
    return True


def retarget(edge, bounds, start, height_log):
    left = set(factor(edge["P"]))
    right = set(factor(edge["Q"]))
    assert (left <= CENTRE and right.isdisjoint(CENTRE)) or (right <= CENTRE and left.isdisjoint(CENTRE))
    assert set(map(int, edge["targets"])) == left | right
    new_targets = {}
    log_2 = arb(2).log()
    for prime_text, old_target in edge["targets"].items():
        prime = int(prime_text)
        # The centre factors enter the Padé identity squared. The stripping
        # index therefore counts twice the valuation on the actual row.
        slope = bounds.slopes[prime] / (2 if prime in CENTRE else 1)
        tau = 1 - 2 * slope / bounds.z
        loss = (slope * (1 - bounds.log_kappa / bounds.z)).max(arb(0)) + log_2
        large_m = tau - loss / height_log
        small_m = 1 - (slope * (start + 1) + log_2) / height_log
        limit = 10000 * large_m.min(small_m)
        target = floor(float(limit.mid()))
        if not limit > target:
            target -= 1
        assert old_target <= target < 10000 and limit > target
        new_targets[prime_text] = target
    return new_targets


def higher_rate_records(edge, checked, rates, height_log):
    shape = tuple(edge["shape"])
    minimum_rate = Fraction(edge["G"])
    starts = defaultdict(list)
    for rate, start in rates:
        if rate > minimum_rate:
            starts[rate].append(start)
    for rate, eligible_starts in starts.items():
        start = max(edge["M0"], min(eligible_starts))
        bounds = endpoint(edge["P"], edge["Q"], shape, rate)
        if passes(edge, bounds, start, height_log):
            targets = retarget(edge, bounds, start, height_log)
            if any(value > checked["targets"][prime] for prime, value in targets.items()):
                yield dict(edge, G=str(rate), M0=start, targets=targets)


def targets(edge):
    return tuple(edge["targets"].get(str(prime), ABSENT) for prime in PRIMES)


def maximal_targets(edges):
    strongest = []
    for vector in sorted({targets(edge) for edge in edges}, reverse=True):
        if not any(all(a >= b for a, b in zip(prev, vector)) for prev in strongest):
            strongest.append(vector)
    return strongest


def write_jobs(path, pending):
    shapes = [{"shape": s, "G": str(g), "M0": m} for s, (g, m) in sorted(pending.items())]
    path.write_text(json.dumps({"shapes": shapes}) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edges", type=Path)
    parser.add_argument("certificates", type=Path, nargs="*")
    parser.add_argument("--height-bits", type=int, default=6957362)
    parser.add_argument("--pending", type=Path)
    parser.add_argument("--priority", type=Path)
    parser.add_argument("--retained", type=Path)
    parser.add_argument("--retarget", action="store_true", help="raise checked targets at the given height")
    args = parser.parse_args()

    ctx.prec = 384
    height_log = args.height_bits * arb(2).log()
    certification = certified_starts(args.certificates)
    count = Counter()
    pending = {}
    pending_by_targets = defaultdict(list)
    retained = []
    higher_rates = []
    covered = set()
    edges = read_json(args.edges)["edges"]
    for edge in edges:
        shape = tuple(edge["shape"])
        rate = Fraction(edge["G"])
        start = edge["M0"]
        assert rate == content_premise(*shape)
        candidates = [m for g, m in certification[shape] if g >= rate]
        if not candidates:
            previous_rate, previous_start = pending.get(shape, (rate, start))
            pending[shape] = max(rate, previous_rate), min(start, previous_start)
            pending_by_targets[targets(edge)].append(edge)
            count["content missing"] += 1
            continue
        raised = max(start, min(candidates))
        bounds = endpoint(edge["P"], edge["Q"], shape, rate)
        if passes(edge, bounds, raised, height_log):
            covered.add(targets(edge))
            record = dict(edge, M0=raised)
            if args.retarget:
                record["targets"] = retarget(edge, bounds, raised, height_log)
                count["retargeted"] += record["targets"] != edge["targets"]
                higher_rates.extend(higher_rate_records(edge, record, certification[shape], height_log))
            retained.append(record)
            count["raised start" if raised > start else "original start"] += 1
        else:
            count["endpoints fail"] += 1

    if args.pending is not None:
        write_jobs(args.pending, pending)
    if args.priority is not None:
        priority = {}
        strongest = maximal_targets(edges)
        for vector in strongest:
            choices = pending_by_targets[vector]
            if vector not in covered and choices:
                edge = min(choices, key=lambda e: (e["M0"], sum(e["shape"]), e["shape"]))
                shape = tuple(edge["shape"])
                priority[shape] = pending[shape]
        write_jobs(args.priority, priority)
        print(f"{len(strongest)} maximal target vectors, {len(priority)} priority content jobs.")
    if args.retained is not None:
        args.retained.write_text(json.dumps({"edges": retained + higher_rates}) + "\n", encoding="utf-8")
    print(f"At 2^{args.height_bits}: {count['original start']} original starts, "
          f"{count['raised start']} raised starts, {count['endpoints fail']} endpoint failures, "
          f"{count['content missing']} edges on {len(pending)} shapes still need content certificates.")
    if args.retarget:
        print(f"Raised one or more endpoints on {count['retargeted']} retained edges.")
        if higher_rates:
            print(f"Added {len(higher_rates)} alternatives using higher certified rates.")


if __name__ == "__main__":
    main()
