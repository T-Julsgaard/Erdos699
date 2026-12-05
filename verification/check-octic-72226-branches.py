"""Refine the archived 72226 corners and screen the retained columns.

The edge input comes from check-octic-72226-envelope.py --edges. Positive LP
solutions are checked in rational arithmetic and use the recorded nonvanishing
metadata. With --record-frontier the replay starts at the 902 record corners,
before the 470 exploratory edges used to obtain the 348 unresolved corners.
With --inherited-frontier it starts at the 674 corners before the earlier 52
square-centre edges. With --open-corners-from it refines only the open corners
from a previous replay. The report does not verify the Padé content or
polynomial premises.
"""

import argparse
import json
import runpy
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


PRIMES = (2, 3, 5, 7)
ROWS = (2, 1, 1, 0)
SCALE = 10000
ABSENT = SCALE + 1
POINT_ROWS = np.repeat(np.arange(8), np.arange(1, 9))


def dominated(vectors, lower, strict=False):
    result = np.zeros(len(vectors), dtype=bool)
    for i in range(0, len(vectors), 128):
        block = vectors[i:i + 128]
        below = (lower[None, :, :] <= block[:, None, :]).all(axis=2)
        if strict:
            below &= (lower[None, :, :] < block[:, None, :]).any(axis=2)
        result[i:i + len(block)] = below.any(axis=1)
    return result


def minimal(vectors):
    distinct = np.unique(vectors, axis=0)
    return distinct[~dominated(distinct, distinct, strict=True)]


def refine(corners, edges):
    targets = np.array([[edge["targets"].get(str(prime), ABSENT) for prime in PRIMES] for edge in edges])
    strongest = -minimal(-targets)
    print(f"{len(edges)} directed edges reduce to {len(strongest)} maximal target vectors.", flush=True)
    current = minimal(np.array(corners))
    active = 0
    for target in strongest:
        satisfied = (current >= target).any(axis=1)
        if satisfied.all():
            continue
        active += 1
        kept, children = current[satisfied], []
        for column, exponent in enumerate(target):
            if exponent == ABSENT:
                continue
            child = current[~satisfied].copy()
            child[:, column] = exponent
            children.append(child)
        raised = minimal(np.concatenate(children))
        raised = raised[~dominated(raised, kept)]
        kept = kept[~dominated(kept, raised, strict=True)]
        current = np.concatenate((kept, raised))
    print(f"{active} alternatives refine {len(corners)} corners to {len(current)}.", flush=True)
    return current


def caps(corner):
    return [max(0, SCALE - sum(SCALE - x for r, x in zip(ROWS, corner) if r == row)) for row in range(8)]


def exact_gap(weights, columns, gain):
    weighted_cover = [sum(w * columns[j]["cover"][k] for j, w in weights) for k in range(len(POINT_ROWS))]
    row_cover = [min(weighted_cover[t*(t + 1)//2:(t + 1)*(t + 2)//2]) for t in range(8)]
    gap = sum(m * Fraction(g, SCALE) for m, g in zip(row_cover, gain))
    gap -= sum(w * columns[j]["degree"] for j, w in weights)
    return gap / sum(row_cover) if sum(row_cover) else Fraction(0)


def column_pool(data, eligible=None):
    columns = data["columns"]
    if eligible is None:
        eligible = {j for j, col in enumerate(columns)
                    if col.get("unconditionally_nonzero") is True or col.get("virtual_block")}
    use = sorted(eligible)
    coefficients = np.array([columns[j]["cover"] for j in use], dtype=float)
    degrees = np.array([columns[j]["degree"] for j in use], dtype=float)
    initial = {j for p in data["primal_pool"] for j, _ in p["weights"]} & eligible
    return use, coefficients, degrees, initial


def solve(corners, data, initial_limit, eligible=None):
    columns = data["columns"]
    use, cover, degree, initial = column_pool(data, eligible)
    active = np.array([j for j, col in enumerate(use) if col in initial], dtype=int)
    row_matrix = (POINT_ROWS[:, None] == np.arange(8)).astype(float)
    certificates, open_corners = [], []
    for index, vector in enumerate(corners):
        if initial_limit is not None and index >= initial_limit:
            break
        corner = vector.tolist()
        gain = caps(corner)
        local = active.copy()
        while True:
            count = len(local)
            a_ub = csr_matrix(np.hstack((-cover[local].T, row_matrix)))
            objective = np.r_[degree[local], -np.asarray(gain) / SCALE]
            result = linprog(objective, A_ub=a_ub, b_ub=np.zeros(36),
                             A_eq=np.r_[np.zeros(count), np.ones(8)][None, :], b_eq=[1],
                             bounds=(0, None), method="highs")
            assert result.success, result.message
            if result.fun < -1e-9:
                weights = [(use[j], Fraction(round(value * 10**8), 10**8))
                           for j, value in zip(local, result.x[:count]) if value > 5e-9]
                gap = exact_gap(weights, columns, gain)
                if gap > 0:
                    certificates.append(dict(corner=corner, gap=str(gap),
                                             weights=[[j, str(w)] for j, w in weights]))
                    active = np.union1d(active, local[np.asarray(result.x[:count]) > 5e-9])
                    break
            prices = degree + cover @ result.ineqlin.marginals
            prices[local] = np.inf
            fresh = np.flatnonzero(prices < -1e-8)
            if not len(fresh):
                open_corners.append(dict(corner=corner, numerical_gap=-float(result.fun)))
                break
            local = np.union1d(local, fresh[np.argsort(prices[fresh])[:64]])
        if (index + 1) % 100 == 0:
            print(f"Screened {index + 1}: {len(certificates)} exact positive gaps, {len(open_corners)} open.", flush=True)
    print(f"Final: {len(certificates)} exact positive gaps and {len(open_corners)} open ",
          f"out of {len(corners)} refined corners.", sep="", flush=True)
    return dict(certificates=certificates, open_corners=open_corners)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="w14 directory from Chhoda's archive")
    parser.add_argument("edges", type=Path, help="JSON from check-octic-72226-envelope.py --edges")
    parser.add_argument("--output", type=Path, help="write certificates and unresolved corners as JSON")
    parser.add_argument("--limit", type=int, help="stop after this many LP checks")
    parser.add_argument("--certified-pencils", type=Path, help="use only replayed B22 pencils and verified explicit factors")
    start = parser.add_mutually_exclusive_group()
    start.add_argument("--record-frontier", action="store_true", help="start from the 902 record corners")
    start.add_argument("--inherited-frontier", action="store_true", help="start from the 674 corners before the record")
    start.add_argument("--open-corners-from", type=Path, help="start from the open corners in a previous output")
    start.add_argument("--zero-frontier", action="store_true", help="start from the single zero corner")
    args = parser.parse_args()
    data = json.loads((args.archive / "own/i8_screen_new2110.json").read_bytes())
    screen_data, = data["results"]
    assert tuple(screen_data["rows"]) == ROWS and len(screen_data["bad"]) == 348
    corners = screen_data["bad"]
    if args.record_frontier or args.inherited_frontier:
        filename = ("weighted89_eight_postquad_frontier.json" if args.inherited_frontier else
                    "weighted89_eight_squarecenter_certified_frontier.json")
        record = json.loads((args.archive / filename).read_bytes())
        assert record["denominator"] == SCALE and tuple(record["primes"]) == PRIMES
        row, = (row for row in record["by_rows"] if tuple(row["rows"]) == ROWS)
        corners = row["frontier"]
        assert len(corners) == (674 if args.inherited_frontier else 902)
    elif args.open_corners_from:
        snapshot = json.loads(args.open_corners_from.read_bytes())
        corners = [entry["corner"] for entry in snapshot["open_corners"]]
        if not corners:
            parser.error("the previous output contains no open corners")
    elif args.zero_frontier:
        corners = [[0] * len(PRIMES)]
    eligible = None
    if args.certified_pencils:
        helpers = runpy.run_path(str(Path(__file__).with_name("check-octic-72226-joins.py")))
        eligible = set(helpers["replayed_column_bounds"](data["columns"], args.certified_pencils))
        print(f"Using {len(eligible)} replayed columns and explicit factors.", flush=True)
    refined = refine(corners, json.loads(args.edges.read_bytes())["edges"])
    output = solve(refined, data, args.limit, eligible)
    if args.output is not None:
        args.output.write_text(json.dumps(output) + "\n", encoding="utf-8")
