"""Cutting-plane search for row-three tangent polynomials, with knapsack pruning.
Same model as tangent.py: F of degree d with multiplicity m_i at the ten points and
contact K along n = 3 at (3, r3) gets x.m + w3 <= d, w3 = min(K sig, beta3 + sig (m_r3 - 1)).
Usage: py tangent6.py mu nu sigma r3 dmax [slack] [withT]"""
import sys, time
import numpy as np
from math import comb
from scipy.optimize import linprog
from fractions import Fraction as Fr
from quartic_nef import PTS, monos, rank_mod
from nef_tau import curves
from nef_asym import extra

mu, nu, sig, r3 = float(Fr(sys.argv[1])), float(Fr(sys.argv[2])), float(Fr(sys.argv[3])), int(sys.argv[4])
dmax = int(sys.argv[5]); slack = int(sys.argv[6]) if len(sys.argv) > 6 else 6
withT = len(sys.argv) > 7 and sys.argv[7] == "T"
beta3 = (1 - mu) if r3 < 0 else (1 - nu); R3 = 0 if r3 < 0 else 6 + r3
P1 = 32749

def rows_for(d, m, K):
    ms = monos(d); rows = []
    for idx, ((p, q), mm) in enumerate(zip(PTS, m)):
        need = set((al, be) for al in range(mm) for be in range(mm - al))
        if idx == R3: need |= set((0, be) for be in range(K))
        for al, be in need:
            rows.append([comb(a, al) * comb(b, be) * p ** (a - al) * q ** (b - be) if a >= al and b >= be else 0 for (a, b) in ms])
    return rows, len(ms)

def rank_np(rows, nc, pr=P1):
    if not rows: return 0
    M = np.array(rows, dtype=np.int64) % pr; rk = 0
    for c in range(nc):
        nz = np.nonzero(M[rk:, c])[0]
        if len(nz) == 0: continue
        piv = rk + nz[0]; M[[rk, piv]] = M[[piv, rk]]
        M[rk] = M[rk] * pow(int(M[rk, c]), pr - 2, pr) % pr
        f = M[:, c].copy(); f[rk] = 0
        M = (M - np.outer(f, M[rk])) % pr
        rk += 1
        if rk == M.shape[0]: break
    return rk

def w3(m, K): return min(K * sig, beta3 + sig * max(m[R3] - 1, 0))

ex = (lambda c: extra(c, sig, 0, 0)) if r3 < 0 else (lambda c: extra(c, 0, sig, r3))
cons = [(c[0], tuple(c[1]), ex(c)) for c in curves if ex(c) is not None]
if withT and r3 < 0:
    cons.append((4, (1,2,2,1,2,1,0,0,0,0), min(4*sig, beta3)))
    cons.append((6, (1,3,3,2,2,2,0,1,1,0), min(6*sig, beta3)))
elif withT: cons.append((4, (0,2,2,2,1,1,0,1,0,0), min(4*sig, beta3) if r3 == 1 else 0))

def solve():
    A = [list(mv[1:]) for d, mv, e in cons]; b = [d - e - mu * mv[0] for d, mv, e in cons]
    res = linprog(np.zeros(9), A_ub=A, b_ub=b, A_eq=[[1,1,0,0,0,0,0,0,0],[0,0,1,1,1,0,0,0,0],[0,0,0,0,0,1,1,1,1]],
                  b_eq=[1, 1, nu], bounds=[(0, None)] * 9, method="highs")
    return None if res.status else np.r_[mu, res.x]

def search(x, d):
    N = (d + 1) * (d + 2) // 2; budget0 = N + slack
    order = sorted(range(10), key=lambda i: -x[i]); xs = [x[i] for i in order]
    # best[pos][c] = max sum x_i m_i over order[pos:] with condition cost <= c
    best = [[0.0] * (budget0 + 1) for _ in range(11)]
    for pos in range(9, -1, -1):
        for c in range(budget0 + 1):
            v = 0.0
            for mm in range(d + 1):
                cc = mm * (mm + 1) // 2
                if cc > c: break
                v = max(v, xs[pos] * mm + best[pos + 1][c - cc])
            best[pos][c] = v
    found = None; checks = 0
    for K in range(0, d + 1):
        wmax = max(K * sig, 0)  # w3 <= K sig
        def rec(pos, m, cost, s):
            nonlocal found, checks
            if s + best[pos][budget0 - cost] + d * sig - d <= 1e-9: return
            if found and (s + best[pos][budget0 - cost] + K * sig + beta3 - d) / d <= found[0] / found[1]: pass
            if pos == 10:
                KK = max(K, m[R3]); val = s + w3(m, KK) - d
                if val > 1e-9 and (found is None or val / d > found[0] / found[1]):
                    rows, NN = rows_for(d, m, KK); checks += 1
                    if rank_np(rows, NN) < NN and rank_mod(rows, NN) < NN:
                        found = (val, d, tuple(m), KK)
                return
            i = order[pos]
            for v in range(d + 1):
                c = cost + v * (v + 1) // 2
                if c > budget0: break
                mm = list(m); mm[i] = v
                rec(pos + 1, mm, c, s + x[i] * v)
        rec(0, [0] * 10, K, 0.0)
    return found, checks

t0 = time.time()
for it in range(60):
    x = solve()
    if x is None:
        print("INFEASIBLE: sigma =", sig, "excluded at r3 =", r3, f"({time.time()-t0:.0f}s)"); break
    found = None
    for d in range(2, dmax + 1):
        b, ch = search(x, d)
        if b and (found is None or b[0] / b[1] > found[0] / found[1]): found = b
    if not found:
        print("no violator up to degree", dmax, "; surviving x =", np.round(x, 4), f"({time.time()-t0:.0f}s)"); break
    val, d, m, K = found
    print(f"iter {it}: violator deg {d} m={m} K={K} excess {val:.4f} ({time.time()-t0:.0f}s)", flush=True)
    cons.append((d, m, w3(m, K)))
