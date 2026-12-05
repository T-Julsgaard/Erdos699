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
CLASS20826 = "--20826" in sys.argv
PR = (2, 3, 5, 7)
ROW = {2: 2, 3: 0, 5: 1, 7: 1} if CLASS20826 else {2: 0, 3: 2, 5: 1, 7: 1}
SUFFIX = "-20826" if CLASS20826 else ""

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
if CLASS20826:
    # The class 20826 mod 88200 has positions (2,0,1,1): the screen's columns and primals are reused with the rows of
    # 2 and 3 exchanged. check() reads ROWS from the checker's globals, so the gaps, the smooth valuations of the other
    # rows and the cofactor term are all recomputed for these positions.
    G["check"].__globals__["ROWS"] = ROWS = [2, 0, 1, 1]
    assert G["capacities"].__globals__["ROWS"] == [2, 0, 1, 1]
assert BRANCHES == [(47, 5399), (199, 5099), (299, 0)]

# float screen of the primal pool, used only to choose which primal to check exactly
M, D = [], []
for p in screen["primal_pool"]:
    mu = np.array(p["mu"], float)
    M.append(mu / mu.sum())
    D.append(sum(w * columns[i]["degree"] for i, w in p["weights"] if w > 0) / mu.sum())
if CLASS20826:
    # add the 948 primal solutions of the archived 20826 certificate; its 28 columns are screen columns
    cert = J0 = json.loads((W / "own/i8_cert20826_certificate.json").read_text())
    index = cert["source_column_indices"]
    assert all(cert["columns"][k]["degree"] == columns[i]["degree"] and cert["columns"][k]["cover"] == columns[i]["cover"]
               and cert["columns"][k].get("poly") == columns[i].get("poly") for k, i in enumerate(index))
    seen = set()
    for record in cert["new_proved_rows"][0]["tail"]:
        weights = tuple((index[k], Q(w)) for k, w in record["weights"])
        if weights in seen:
            continue
        seen.add(weights)
        pool.append(list(weights))
        mu = np.array([min(sum(float(w) * columns[i]["cover"][k] for i, w in weights) for k in range(36)
                           if sum(G["POINTS"][k]) == t) for t in range(8)])
        M.append(mu / mu.sum())
        D.append(sum(float(w) * columns[i]["degree"] for i, w in weights) / mu.sum())
    print(f"20826 mode: {len(seen)} distinct primals of the archived 20826 certificate added to the pool")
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
    # The two B22 pair alternatives were proved for 2 on row 0 and 3 on row 2 (n = 2^a u, n - 2 = 3^b v), so they are
    # used only for 67376.
    out = [] if CLASS20826 else [("pair", 0, [(0, 199), (1, 5399)]), ("pair", 1, [(0, 299), (1, 5099)])]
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
    if CLASS20826:
        # the single 7/6 square-centre edge of the 20826 certificate (check-eight-frontier.py --pade; content B22)
        e = J("own/i8_edges_20826_cert.json")["edges"][0]
        out.append(("own/i8_edges_20826_cert.json", 0, [(PR.index(int(p)), int(a)) for p, a in e["targets"].items()]))
        for i, e in enumerate(json.loads((HERE / "new-edges-20826.json").read_text())["edges"]):
            out.append(("new-edges-20826.json", i, [(PR.index(e["p"]), e["ap"]), (PR.index(e["q"]), e["aq"])]))
        # AP-triple edges (additional_ap_prime_triples.tex): three distinct rows in arithmetic progression, the
        # recorded middle prime on the central row
        for name in ["additional_ap_prime_triples_certificate.json", "additional_ap_fresh_contents_certificate.json",
                     "additional_ap_content977_endpoints_certificate.json",
                     "additional_ap_content312328_endpoints_certificate.json"]:
            for i, e in enumerate(J(name)["edges"]):
                rows = sorted(ROW[p] for p in e["primes"])
                if len(set(rows)) == 3 and rows[1] - rows[0] == rows[2] - rows[1] and ROW[e["middle_prime"]] == rows[1]:
                    out.append((name, i, [(PR.index(int(p)), int(a)) for p, a in e["targets"].items()]))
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
        for pid in order[:40]:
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


clauses = candidates() if SEARCH else [(f, i, [tuple(x) for x in t]) for f, i, t in json.loads((HERE / f"bypass-clauses{SUFFIX}.json").read_text())]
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
assert len(open_) == 0, f"{len(open_)} corners remain open: {open_[:10].tolist()}"
assert all(r["threshold_bits"] < BOUND and r["cutoff_bits"] < BOUND for r in closed)
from collections import Counter
print(f"From (0,0,0,0), {len(active)} branching clauses close every corner: {len(closed)} closed corners, "
      f"least exact gap {float(min(Q(r['gap']) for r in closed)):.3g}, largest height threshold "
      f"{max(r['threshold_bits'] for r in closed):.0f} bits, largest cutoff {max(r['cutoff_bits'] for r in closed)} bits "
      f"(bound 2^{BOUND})")
print("clauses by family:", dict(Counter(f for f, _, _ in active)))
if SEARCH:
    (HERE / f"bypass-clauses{SUFFIX}.json").write_text(json.dumps(active) + "\n")
json.dump({"bound_bits": BOUND, "clauses": active, "closed": closed}, open(HERE / f"bypass-frontier{SUFFIX}.json", "w"))
