"""Cutting-plane search for index-five contact polynomials on top of the curve family of qcover.py.
Usage: py qsearch.py mu nu t0 r0 rho dmax [slack]"""
import sys, time, pickle
import numpy as np
from math import comb
from fractions import Fraction as Fr
from scipy.optimize import linprog
from qcover import PTS
P1 = 32749

def monos(d): return [(a, b) for a in range(d + 1) for b in range(d + 1 - a)]
def rows_for(d, m, si, K):
    ms = monos(d); rows = []
    for idx, ((p, q), mm) in enumerate(zip(PTS, m)):
        need = set((al, be) for al in range(mm) for be in range(mm - al))
        if idx == si: need |= set((0, be) for be in range(K))
        for al, be in need:
            rows.append([(comb(a, al) * comb(b, be) * p ** (a - al) * q ** (b - be)) % P1 if a >= al and b >= be else 0 for (a, b) in ms])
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

def make(mu, nu, s, rho):
    si = PTS.index(s); beta = 1 - mu if s[0] == 0 else 1 - nu
    def w(m, K): return 0.0 if K == 0 else min(K * rho, beta + rho * max(m[si] - 1, 0))
    fam = pickle.load(open(f'curves3_{s[0]}{s[1]}.pkl', 'rb'))
    cons = []
    for d, m, K, F in fam:
        if all((m[i] >= 1) == (PTS[i][0] == s[0]) for i in range(15)) and d == 1: cons.append((1, m, beta))
        else: cons.append((d, m, w(m, min(K, d)) if m[si] else 0.0))
    return si, w, cons

def solve_x(mu, nu, cons):
    A = [list(mv) + [1.0] for d, mv, e in cons]; b = [d - e for d, mv, e in cons]
    Aeq = [[1 if p[0] == t else 0 for p in PTS] + [0] for t in range(5)]
    res = linprog([0] * 15 + [-1.0], A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[mu, nu, 1, 1, 1],
                  bounds=[(0, None)] * 15 + [(None, 1)], method='highs')
    if res.status: return None, None
    return res.x[:15], res.x[15]

def search(x, d, si, w, rho, slack, tmax):
    N = (d + 1) * (d + 2) // 2; B0 = N + slack
    order = sorted(range(15), key=lambda i: -x[i]); xs = [x[i] for i in order]
    best = [[0.0] * (B0 + 1) for _ in range(16)]
    for pos in range(14, -1, -1):
        for c in range(B0 + 1):
            v = 0.0
            for mm in range(d + 1):
                cc = mm * (mm + 1) // 2
                if cc > c: break
                v = max(v, xs[pos] * mm + best[pos + 1][c - cc])
            best[pos][c] = v
    found = None; t0 = time.time()
    for K in range(d, -1, -1):
        def rec(pos, m, cost, s):
            nonlocal found
            if time.time() - t0 > tmax: return
            if s + best[pos][B0 - cost] + K * rho - d <= 1e-9: return
            if pos == 15:
                KK = max(K, m[si]) if K else 0
                if K == 0 and m[si]: return
                val = s + w(m, KK) - d
                if val > 1e-9 and (found is None or val > found[0]):
                    rows, NN = rows_for(d, m, si, KK)
                    if rank_np(rows, NN) < NN: found = (val, d, tuple(m), KK)
                return
            i = order[pos]
            for v in range(d + 1):
                c = cost + v * (v + 1) // 2 + (0 if i != si or not K else 0)
                if c > B0: break
                mm = list(m); mm[i] = v
                rec(pos + 1, mm, c, s + x[i] * v)
        rec(0, [0] * 15, K if K else 0, 0.0)
    return found

def run(mu, nu, s, rho, dmax, slack=4, tmax=120, verbose=True):
    si, w, cons = make(mu, nu, s, rho); t0 = time.time()
    for it in range(40):
        x, sl = solve_x(mu, nu, cons)
        if x is None or sl < -1e-9:
            if verbose: print(f'EXCLUDED rho={rho} ({it} cuts, {time.time()-t0:.0f}s)'); return False, cons
        found = None
        for d in range(3, dmax + 1):
            b = search(x, d, si, w, rho, slack, tmax)
            if b: found = b; break
        if not found:
            if verbose: print(f'survives rho={rho} to degree {dmax}; slack {sl:.4f}; x={np.round(x,3)} ({time.time()-t0:.0f}s)'); return True, cons
        val, d, m, K = found
        if verbose: print(f'  cut {it}: deg {d} K={K} m={m} excess {val:.4f} ({time.time()-t0:.0f}s)', flush=True)
        cons.append((d, m, w(m, K)))
    return None, cons

if __name__ == '__main__':
    a = sys.argv
    run(float(Fr(a[1])), float(Fr(a[2])), (int(a[3]), int(a[4])), float(Fr(a[5])), int(a[6]), int(a[7]) if len(a) > 7 else 4)
