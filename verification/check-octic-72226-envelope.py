"""Exploratory screen for the square-centre Padé alternatives at 72226.

This compares an optimistic target for each shape with the unresolved corners
of Chhoda's screen. With --directed it then checks endpoint inequalities for
the survivors at 384 bits. The initial screen is floating point, and the
content premises of the resulting edges still need separate certificates.
"""

import argparse
import json
from collections import Counter
from itertools import combinations
from math import floor, isqrt, log, prod
from pathlib import Path

import numpy as np


PRIMES = (2, 3, 5, 7)
CENTRE = {3, 5}
SEEDS = ((3, 2), (4, 3), (5, 4), (9, 8), (15, 14), (16, 15), (28, 27), (225, 224))
HEIGHT_LOG = 1_000_000 * log(2)


def small_prime_powers(value):
    powers = {}
    for prime in PRIMES:
        power = 0
        while value % prime == 0:
            value //= prime
            power += 1
        if power:
            powers[prime] = power
    return powers if value == 1 else None


def split_seed(left, right):
    return bool(left and right) and (
        (left.keys() <= CENTRE and right.keys().isdisjoint(CENTRE)) or
        (right.keys() <= CENTRE and left.keys().isdisjoint(CENTRE))
    )


def lehmer_seeds():
    """Use Lehmer's first four Pell solutions at each of the 15 discriminants."""
    pairs = set()
    for size in range(len(PRIMES) + 1):
        for primes in combinations(PRIMES, size):
            delta = prod(primes)
            if delta == 2:
                continue
            discriminant = 2 * delta
            y0 = 1
            while True:
                square = 1 + discriminant * y0**2
                x0 = isqrt(square)
                if x0 * x0 == square:
                    break
                y0 += 1
            x, y = 1, 0
            for _ in range(4):
                x, y = x * x0 + discriminant * y * y0, x * y0 + y * x0
                assert x % 2 == 1 and x*x - discriminant*y*y == 1
                p_seed, q_seed = (x + 1) // 2, (x - 1) // 2
                if split_seed(small_prime_powers(p_seed), small_prime_powers(q_seed)):
                    pairs.add((p_seed, q_seed))
    return tuple(sorted(pairs))


def content_envelope(total, parts, steps):
    """Sum the first steps and bound the remaining positive terms by an integral."""
    greatest_part = parts.max(axis=0)
    upper = total**2 / (greatest_part * steps)
    for t in range(2, steps + 1):
        floors, residues = np.divmod(parts * t, total)
        eligible = (floors.sum(axis=0) == t - 2) & (residues != 0).all(axis=0)
        gap = total / t - (parts / (floors + 1)).max(axis=0)
        upper += np.where(eligible, np.maximum(gap, 0), 0)
    return 0.98 * upper


def finite_content(total, parts):
    result = np.empty(len(total))
    for start in range(0, len(total), 128):
        block = slice(start, start + 128)
        totals = total[block, None]
        sizes = parts[:, block, None]
        t = np.arange(2, 30 * totals.max() + 1)
        floors, residues = np.divmod(sizes * t, totals)
        eligible = (t <= 30 * totals) & (floors.sum(axis=0) == t - 2) & (residues != 0).all(axis=0)
        gap = totals / t - (sizes / (floors + 1)).max(axis=0)
        rate = np.where(eligible, np.maximum(gap, 0), 0).sum(axis=1)
        # A rounded-up numerical cushion keeps shapes whose rate is near a floor boundary.
        result[block] = 0.98 * np.floor(1000 * rate + 1e-8) / 1000
    return result


def mode_log(first, middle, last, total, ratio):
    coefficient = first * (1 + ratio) + middle + ratio * last
    peak = 2 * first / (coefficient + np.sqrt(coefficient**2 - 4 * ratio * total * first))
    return first * np.log(peak) + middle * np.log1p(-peak) + last * np.log1p(-ratio * peak)


def projected_corners(corners, columns):
    projected = np.unique(corners[:, columns], axis=0)
    keep = []
    for corner in projected:
        dominated = (projected <= corner).all(axis=1) & (projected < corner).any(axis=1)
        if not dominated.any():
            keep.append(corner)
    return np.array(keep)


def best_corner_margins(z, c, h, left, right, support, corners):
    optimistic = np.array([
        1 - (1 if prime in CENTRE else 2) * log(prime) *
        (left[prime] * h if prime in left else right[prime] * c) / z
        for prime in support
    ])
    margins = np.full(len(z), -np.inf)
    for corner in corners:
        margins = np.maximum(margins, (optimistic - corner[:, None]).min(axis=0))
    return margins


def screen(archive, maximum_c, e_multiple, steps, refine_steps):
    screen_data = json.loads((archive / "own/i8_screen_new2110.json").read_bytes())["results"]
    assert len(screen_data) == 1 and screen_data[0]["rows"] == [2, 1, 1, 0]
    corners = np.array(screen_data[0]["bad"]) / 10000
    assert corners.shape == (348, 4)

    assert lehmer_seeds() == SEEDS
    seeds = []
    for p_seed, q_seed in SEEDS:
        left, right = small_prime_powers(p_seed), small_prime_powers(q_seed)
        assert p_seed - q_seed == 1
        assert split_seed(left, right)
        support = tuple(sorted(left | right))
        targets = projected_corners(corners, [PRIMES.index(prime) for prime in support])
        seeds.append((p_seed, q_seed, left, right, support, targets))

    best = {}
    candidates = Counter()
    finite_candidates = Counter()
    best_finite = {}
    survivors = []
    for c in range(2, maximum_c + 1):
        d, e = np.meshgrid(np.arange(1, c), np.arange(1, e_multiple * c + 1), indexing="ij")
        d, e = d.ravel(), e.ravel()
        b, total = c - d, c + e
        parts = np.array([e, b, d])
        content = content_envelope(total, parts, steps)
        entropy = total * np.log(total) - (parts * np.log(parts)).sum(axis=0)

        for p_seed, q_seed, left, right, support, targets in seeds:
            eta = 1 / p_seed
            q_log = entropy + mode_log(b, d, e, total, 1 - eta)
            e_log = entropy + mode_log(e, d, b, total, eta)
            z_base = c * log(q_seed) + e * log(p_seed) - e_log
            z = z_base + content
            omega = b * log(p_seed) - q_log + content
            h = c + e - d
            viable = (omega > 0) & (z > h * log(p_seed)) & (z > c * log(q_seed))
            if not viable.any():
                continue
            d_valid, e_valid, h_valid = d[viable], e[viable], h[viable]
            margins = best_corner_margins(z[viable], c, h_valid, left, right, support, targets)
            promising = margins > 0
            if promising.any() and refine_steps > steps:
                full_selection = np.flatnonzero(viable)[promising]
                refined_content = content_envelope(total[full_selection], parts[:, full_selection], refine_steps)
                refined_z = z_base[full_selection] + refined_content
                refined_omega = omega[full_selection] - content[full_selection] + refined_content
                refined_margins = best_corner_margins(refined_z, c, h_valid[promising], left, right, support, targets)
                refined_margins[(refined_omega <= 0) | (refined_z <= h_valid[promising] * log(p_seed)) |
                                (refined_z <= c * log(q_seed))] = -np.inf
                margins[promising] = refined_margins
            key = p_seed, q_seed
            best_index = int(margins.argmax())
            margin = float(margins[best_index])
            if np.isfinite(margin) and (key not in best or margin > best[key][0]):
                best[key] = (margin, (c, int(d_valid[best_index]), int(e_valid[best_index])))
            indices = np.flatnonzero(viable)[margins > 0]
            candidates[key] += len(indices)
            if not len(indices):
                continue
            content_used = finite_content(total[indices], parts[:, indices])
            final_z = z_base[indices] + content_used
            final_omega = omega[indices] - content[indices] + content_used
            final_viable = ((final_omega > 0) & (final_z > h[indices] * log(p_seed)) &
                            (final_z > c * log(q_seed)) & (2001 * final_z < 2 * HEIGHT_LOG))
            indices = indices[final_viable]
            final_margins = best_corner_margins(final_z[final_viable], c, h[indices], left, right, support, targets)
            for index, value in zip(indices[final_margins > 0], final_margins[final_margins > 0]):
                shape = (c, int(d[index]), int(e[index]))
                survivors.append([p_seed, q_seed, *shape, float(value)])
                if key not in best_finite or value > best_finite[key][0]:
                    best_finite[key] = (float(value), shape)
                finite_candidates[key] += 1

    for p_seed, q_seed in SEEDS:
        key = p_seed, q_seed
        margin, shape = best.get(key, (float("-inf"), None))
        print(f"{p_seed}/{q_seed}: best optimistic margin {margin:.8f} at {shape}, "
              f"{candidates[key]} shapes with positive margin, {finite_candidates[key]} using the finite rate; "
              f"best finite {best_finite.get(key)}")
    return survivors, np.rint(corners * 10000).astype(int).tolist()


def directed_edges(survivors, corners):
    from flint import arb, ctx

    from octic_squarecentre import content_premise, endpoint

    ctx.prec = 384
    log_two = arb(2).log()
    height_log = 1_000_000 * log_two
    output = []
    covered = set()
    examined = Counter()
    edge_counts = Counter()
    best_margins = [None] * len(corners)
    for p_seed, q_seed, c, d, e, _ in survivors:
        shape = (c, d, e)
        key = (p_seed, q_seed)
        examined[key] += 1
        content = content_premise(*shape)
        bounds = endpoint(p_seed, q_seed, shape, content)
        if not (bounds.omega > 0 and bounds.z > 0):
            continue
        start = max(2000, floor(float((bounds.log_large_bound / bounds.omega).upper())) + 1)
        if not (start * bounds.omega > bounds.log_large_bound and 2 * height_log > (start + 1) * bounds.z):
            continue

        targets = {}
        for prime in bounds.slopes:
            tau, loss = bounds.losses(prime)
            ordinary = floor(float((tau - (loss + log_two) / height_log).mid()) * 10000) - 1
            target = (10000 + ordinary) // 2 - 1 if prime in CENTRE else ordinary
            if target <= 0 or target >= 10000:
                break
            checked_ordinary = 2 * target - 9998 if prime in CENTRE else ordinary
            large, small = bounds.target_margins(prime, checked_ordinary, start, height_log)
            if not (large > 0 and small > 0):
                break
            targets[prime] = target
        if len(targets) != len(bounds.slopes):
            continue

        margins = [min(target - corner[PRIMES.index(prime)] for prime, target in targets.items())
                   for corner in corners]
        for index, value in enumerate(margins):
            if best_margins[index] is None or value > best_margins[index]:
                best_margins[index] = value
        hits = {index for index, margin in enumerate(margins) if margin > 0}
        if hits:
            covered.update(hits)
            edge_counts[key] += 1
            output.append(dict(P=p_seed, Q=q_seed, shape=shape, M0=start, G=str(content), targets=targets))

    for key in examined:
        print(f"{key[0]}/{key[1]}: {edge_counts[key]} directed edges cut corners out of {examined[key]} candidates",
              flush=True)
    print(f"Directed endpoints cover {len(covered)} of {len(corners)} corners on the content premises.")
    remaining = [margin for index, margin in enumerate(best_margins) if index not in covered]
    if remaining:
        print(f"Uncovered margins among the checked shapes, in 1/10000 units: {min(remaining)}..{max(remaining)}")
    return {"edges": output, "best_margins": best_margins}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="w14 directory from Chhoda's archive")
    parser.add_argument("--max-c", type=int, default=120)
    parser.add_argument("--e-multiple", type=int, default=5)
    parser.add_argument("--steps", type=int, default=64)
    parser.add_argument("--refine-steps", type=int, default=512)
    parser.add_argument("--directed", action="store_true", help="verify the endpoint inequalities on surviving shapes")
    parser.add_argument("--edges", type=Path, help="write the conditional edges and per-corner margins as JSON")
    args = parser.parse_args()
    assert args.max_c >= 2 and args.e_multiple >= 1 and args.steps >= 2
    survivors, corners = screen(args.archive, args.max_c, args.e_multiple, args.steps, args.refine_steps)
    if args.directed or args.edges is not None:
        results = directed_edges(survivors, corners)
        if args.edges is not None:
            args.edges.write_text(json.dumps(results) + "\n", encoding="utf-8")
