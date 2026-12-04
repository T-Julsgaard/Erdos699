"""Cutting-plane search for polynomials with contact along n = 3 at C_{r3}.
Constraint of F: x.m(F) + w3(F) <= deg F, with w3 >= min(K*sigma, beta3 + sigma*(m_r3-1)),
K = order of F(3, r3+J) in J.  Find violators at the LP-optimal x, add, repeat."""
import sys, itertools
import numpy as np
from math import comb
from scipy.optimize import linprog
from fractions import Fraction as Fr
from quartic_nef import PTS, monos, rank_mod
from nef_tau import curves
from nef_asym import extra

mu, nu, sig, r3 = float(Fr(sys.argv[1])), float(Fr(sys.argv[2])), float(Fr(sys.argv[3])), int(sys.argv[4])
dmax = int(sys.argv[5]) if len(sys.argv) > 5 else 5
beta3 = (1 - mu) if r3 < 0 else (1 - nu)
R3 = 0 if r3 < 0 else 6 + r3


def rows_for(d, m, K):
    ms = monos(d)
    rows = []
    for idx, ((p, q), mm) in enumerate(zip(PTS, m)):
        need = set((al, be) for al in range(mm) for be in range(mm - al))
        if idx == R3:
            need |= set((0, be) for be in range(K))
        for al, be in need:
            rows.append([comb(a, al) * comb(b, be) * p ** (a - al) * q ** (b - be)
                         if a >= al and b >= be else 0 for (a, b) in ms])
    return rows, len(ms)


def w3(m, K):
    mr = m[R3]
    return min(K * sig, beta3 + sig * max(mr - 1, 0))


cons = [(c[0], tuple(c[1]), (extra(c, sig, 0, 0) if r3 < 0 else extra(c, 0, sig, r3))) for c in curves if (extra(c, sig, 0, 0) if r3 < 0 else extra(c, 0, sig, r3)) is not None]


def solve():
    A_ub = [list(mv[1:]) for d, mv, e in cons]
    b_ub = [d - e - mu * mv[0] for d, mv, e in cons]
    res = linprog(np.r_[np.zeros(9)], A_ub=A_ub, b_ub=b_ub,
                  A_eq=[[1, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 1, 1, 1]],
                  b_eq=[1, 1, nu], bounds=[(0, None)] * 9, method="highs")
    return None if res.status else np.r_[mu, res.x]


def search(x, d):
    """Find (m, K) realizable at degree d with x.m + w3 - d maximal (> 0)."""
    N = (d + 1) * (d + 2) // 2
    best = None
    order = sorted(range(10), key=lambda i: -x[i])
    for K in range(0, d + 1):
        def rec(pos, m, cost):
            nonlocal best
            if pos == 10:
                val = sum(xi * mi for xi, mi in zip(x, m)) + w3(m, max(K, m[R3])) - d
                if val > 1e-9 and (best is None or val > best[0]):
                    rows, NN = rows_for(d, m, max(K, m[R3]))
                    if rank_mod(rows, NN) < NN:
                        best = (val, d, tuple(m), max(K, m[R3]))
                return
            i = order[pos]
            for v in range(d + 1):
                c = cost + v * (v + 1) // 2
                if c > N + 6:
                    break
                mm = list(m); mm[i] = v
                rec(pos + 1, mm, c)
        rec(0, [0] * 10, K)
    return best


for it in range(40):
    x = solve()
    if x is None:
        print("INFEASIBLE: the listed and found polynomials exclude sigma =", sig, "at r3 =", r3)
        break
    found = None
    for d in range(2, dmax + 1):
        b = search(x, d)
        if b and (found is None or b[0] / b[1] > found[0] / found[1]):
            found = b
    if not found:
        print("no violator up to degree", dmax, "; surviving x =", np.round(x, 4))
        break
    val, d, m, K = found
    print(f"iter {it}: violator deg {d} m={m} K={K} excess {val:.4f}")
    cons.append((d, m, w3(m, K)))
