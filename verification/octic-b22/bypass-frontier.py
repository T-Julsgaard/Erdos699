"""B22: a frontier for the rows (0,2,1,1) at 67376 mod 88200 that does not use the archived record frontier.

The archived record frontier (`weighted89_eight_squarecenter_certified_frontier.json`, 948 corners for these rows) rests
on a chain of 873 files, 571 of them missing from the archive, including the certificates of its middle-prime-5 base
(`pairwise_fresh_certificate.json`, several `weighted_product_pade_*` files) and of the 104 `edge37` pairwise edges.

This script starts instead from the single corner (0,0,0,0) and branches on a short list of OR-clauses, each of the
form "u_p > n^(a_p/10000) for some listed p", where u_p is the cofactor of p on its selected row:

  * the two pair alternatives for (2,3) with explicit thresholds (pair-thresholds.json), as weakened in B22 mode;
  * clauses from archived certificates that are present: `pairwise_permuted_certificate.json`,
    `additional_coincident_prime_triples_certificate.json`, `coefficient_coincident_prime_triples_certificate.json`,
    `coefficient_coincident_full_certificate.json`, whose row hypotheses fit the rows (0,2,1,1);
  * square-centre edges of `own/i8_edges_67376_all98.json` (B9 endpoints, B12 contents).

A corner where a stored primal of the screen `own/i8_screen_n67376all.json` has a positive exact gap is closed and not
branched further. The check of each closing certificate (exact gap, height constant, nonvanishing cutoffs, certified
pencil heights) is the one of check-octic-67376.py in B22 mode, which this script runs first and then reuses.
Inactive clauses are dropped from the stored list; the list `bypass-clauses.json` holds only clauses that branch.

Usage:
  python verification/octic-b22/bypass-frontier.py W14 BOUND_BITS            (replay the stored clause list)
  python verification/octic-b22/bypass-frontier.py W14 BOUND_BITS --search    (rebuild the list from all candidates)
W14 is the extracted `w14` directory of Chhoda's archive. The clauses' own analytic premises are not checked here.
"""
import io
import json
import runpy
import sys
import contextlib
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W = Path(sys.argv[1])
BOUND = int(sys.argv[2])
SEARCH = "--search" in sys.argv
PR = (2, 3, 5, 7)
ROW = {2: 0, 3: 2, 5: 1, 7: 1}

# ---------- the certificate checker of check-octic-67376.py, B22 mode ----------
argv = sys.argv
sys.argv = ["check-octic-67376.py", str(W / "own"), str(HERE / "certified-pencils.json"),
            str(HERE / "branch-certificates.json"), str(BOUND)]
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    G = runpy.run_path(str(HERE.parent / "check-octic-67376.py"))
sys.argv = argv
print("check-octic-67376.py (B22 mode) passes:", buffer.getvalue().strip().replace("\n", " | "))
check, pool, BRANCHES = G["check"], G["pool"], G["BRANCHES"]
screen, columns, ROWS = G["screen"], G["columns"], G["ROWS"]
assert ROWS == [0, 2, 1, 1]
assert BRANCHES == [(47, 5399), (199, 5099), (299, 0)]

# float screen of the primal pool, used only to choose which primal to check exactly
M, D = [], []
for p in screen["primal_pool"]:
    mu = np.array(p["mu"], float)
    M.append(mu / mu.sum())
    D.append(sum(w * columns[i]["degree"] for i, w in p["weights"] if w > 0) / mu.sum())
M, D = np.array(M), np.array(D)


def float_gaps(c):
    e = c / 10000.0
    cap = np.ones((len(c), 8))
    for t in range(8):
        ks = [k for k in range(4) if ROWS[k] == t]
        if ks:
            cap[:, t] = np.maximum(0, 1 - sum(1 - e[:, k] for k in ks))
    return cap @ M.T - D[None, :]


def J(name):
    return json.loads((W / name).read_text())


def candidates():
    """All candidate clauses, in the order of the search: (family, index, [(coordinate, target)])."""
    out = [("pair", 0, [(0, 199), (1, 5399)]), ("pair", 1, [(0, 299), (1, 5099)])]
    for i, e in enumerate(J("pairwise_permuted_certificate.json")["edges"]):
        if e["p"] in PR and e["q"] in PR:
            out.append(("pairwise_permuted_certificate.json", i, [(PR.index(e["p"]), e["ap"]), (PR.index(e["q"]), e["aq"])]))
    for name in ["additional_coincident_prime_triples_certificate.json", "coefficient_coincident_prime_triples_certificate.json",
                 "coefficient_coincident_full_certificate.json"]:
        for i, e in enumerate(J(name)["edges"]):
            shared = e.get("shared_primes") or [p for p in e["primes"] if p != e["singleton_prime"]]
            if len({ROW[p] for p in shared}) == 1 and ROW[e["singleton_prime"]] != ROW[shared[0]]:
                out.append((name, i, [(PR.index(int(p)), int(a)) for p, a in e["targets"].items()]))
    for i, e in enumerate(J("own/i8_edges_67376_all98.json")["edges"]):
        out.append(("own/i8_edges_67376_all98.json", i, [(PR.index(int(p)), int(a)) for p, a in e["targets"].items()]))
    return out


def minimal(a):
    a = np.unique(a, axis=0)
    keep = np.ones(len(a), bool)
    for i in range(0, len(a), 1000):
        b = a[i:i + 1000]
        below = (a[None] <= b[:, None]).all(2) & ~(a[None] == b[:, None]).all(2)
        keep[i:i + len(b)] = ~below.any(1)
    return a[keep]


def dominated(X, Y, strict):
    out = np.zeros(len(X), bool)
    for i in range(0, len(X), 200):
        b = X[i:i + 200]
        below = (Y[None] <= b[:, None]).all(2)
        if strict:
            below &= ~(Y[None] == b[:, None]).all(2)
        out[i:i + len(b)] = below.any(1)
    return out


def close(corners):
    """Exact closing certificates where the float screen finds a positive gap; returns (closed records, open)."""
    gaps = float_gaps(corners)
    records, still = [], []
    for v, g in zip(corners.tolist(), gaps):
        order = np.argsort(-g)
        done = None
        for pid in order[:5]:
            if g[pid] <= 1e-9:
                break
            try:
                gap, threshold, cutoff = check(pool[pid], v)
            except AssertionError:
                continue
            done = {"corner": v, "primal": int(pid), "gap": str(gap), "threshold_bits": float(threshold), "cutoff_bits": cutoff}
            break
        if done:
            records.append(done)
        else:
            still.append(v)
    return records, np.array(still, dtype=np.int64).reshape(-1, 4)


clauses = candidates() if SEARCH else [(f, i, [tuple(x) for x in t]) for f, i, t in json.loads((HERE / "bypass-clauses.json").read_text())]
if not SEARCH:
    by_key = {(f, i): t for f, i, t in candidates()}
    assert all(by_key[(f, i)] == list(t) for f, i, t in clauses), "stored clauses match the archived targets"
open_ = np.zeros((1, 4), dtype=np.int64)
closed, active = [], []
for family, index, cl in clauses:
    sat = np.zeros(len(open_), bool)
    for k, a in cl:
        sat |= open_[:, k] >= a
    if sat.all():
        continue
    active.append((family, index, [list(x) for x in cl]))
    kept = open_[sat]
    parts = []
    for k, a in cl:
        r = open_[~sat].copy()
        r[:, k] = a
        parts.append(r)
    new = minimal(np.concatenate(parts))
    records, new = close(new)
    closed += records
    if len(new) and len(kept):
        new = new[~dominated(new, kept, False)]
        kept = kept[~dominated(kept, new, True)]
    open_ = np.concatenate([kept, new]) if len(kept) else new
    if len(open_) == 0:
        break
assert len(open_) == 0, f"{len(open_)} corners remain open"
assert all(r["threshold_bits"] < BOUND and r["cutoff_bits"] < BOUND for r in closed)
from collections import Counter
print(f"From (0,0,0,0), {len(active)} branching clauses close every corner: {len(closed)} closed corners, "
      f"least exact gap {float(min(Q(r['gap']) for r in closed)):.3g}, largest height threshold "
      f"{max(r['threshold_bits'] for r in closed):.0f} bits, largest cutoff {max(r['cutoff_bits'] for r in closed)} bits "
      f"(bound 2^{BOUND})")
print("clauses by family:", dict(Counter(f for f, _, _ in active)))
if SEARCH:
    (HERE / "bypass-clauses.json").write_text(json.dumps(active) + "\n")
json.dump({"bound_bits": BOUND, "clauses": active, "closed": closed}, open(HERE / "bypass-frontier.json", "w"))
