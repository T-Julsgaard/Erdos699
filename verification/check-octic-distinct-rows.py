"""LP screen of a record frontier at index eight with the generic column pool (queue item B13, 5 December 2026).

For a position pattern ROWS (the rows of 2,3,5,7) take the record's frontier `by_rows` entry from a frontier file of
Chhoda's archive (for example w14/weighted89_eight_postquad_frontier.json), and the 90,933-column pool stored in the
67376 screen (w14/own/i8_screen_n67376all.json; columns are polynomials or interpolation pencils with covers at the
36 points (s, r-s), r <= 7, so the pool does not depend on the class). For each corner z the LP of Appendix C of the
paper maximizes Gamma(z) = sum_F w_F (sum_r mu_r(F) c_r(z) - D_F) with sum w_F = 1 and mu_r the row minimum of the
weighted cover, where c_r(z) = max(0, 1 - sum_{p: r_p = r}(1 - z_p)). A corner with Gamma <= 0 is not certified by
any column of the pool. For each such corner the script finds, by bisection to 10/10000, the least uniform raise
delta with Gamma(z + delta) > 0.

This is a floating-point screen (scipy HiGHS), a bounded experiment: it measures how far the frontier is from the
reach of row-only columns. It certifies nothing.

Usage: python verification/check-octic-distinct-rows.py POOL FRONTIER "[0,1,2,3]"   (about 15 minutes for 14752)
"""

import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

pool_path, frontier_path, rows = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
columns = json.load(open(pool_path))["columns"]
entry = [r for r in json.load(open(frontier_path))["by_rows"] if r["rows"] == rows]
assert len(entry) == 1, "pattern not in the frontier file"
frontier = entry[0]["frontier"]
POINTS = [(x, t - x) for t in range(8) for x in range(t + 1)]
use = [i for i, c in enumerate(columns) if c.get("unconditionally_nonzero") is True or c.get("virtual_block")]
degree = np.array([float(columns[i]["degree"]) for i in use])
cover = np.array([columns[i]["cover"] for i in use], dtype=float)
row_of_point = np.array([[1.0 if sum(POINTS[k]) == t else 0.0 for t in range(8)] for k in range(36)])
A_ub = csr_matrix(np.hstack([-cover.T, row_of_point]))
A_eq = np.zeros((1, len(use) + 8))
A_eq[0, len(use):] = 1


def capacities(z):
    return [max(0.0, 1 - sum(1 - x / 10000 for r, x in zip(rows, z) if r == t)) for t in range(8)]


def gamma(z):
    result = linprog(np.concatenate([degree, -np.array(capacities(z))]), A_ub=A_ub, b_ub=np.zeros(36),
                     A_eq=A_eq, b_eq=[1], bounds=[(0, None)] * (len(use) + 8), method="highs")
    assert result.status == 0
    return -result.fun


gammas = [gamma(z) for z in frontier]
bad = [z for z, g in zip(frontier, gammas) if g <= 1e-9]
print(f"rows {rows}: {len(frontier)} record corners, {len(bad)} with Gamma <= 0 for every pool column")
deltas = []
for z in bad:
    lo, hi = 0, 4000
    assert gamma([min(9999, x + hi) for x in z]) > 1e-9
    while hi - lo > 10:
        mid = (lo + hi) // 2
        if gamma([min(9999, x + mid) for x in z]) > 1e-9:
            hi = mid
        else:
            lo = mid
    deltas.append(hi)
if deltas:
    d = np.array(deltas)
    print(f"least uniform raise that certifies a failing corner (units 1/10000): min {d.min()}, "
          f"median {int(np.median(d))}, 90th percentile {int(np.percentile(d, 90))}, max {d.max()}")
    worst = bad[int(d.argmax())]
    print(f"hardest corner {worst}, capacities {[round(c, 4) for c in capacities(worst)]}")
