"""Thresholds for sigma with every tangent polynomial found by tangent6.py runs.
Reads the logs named in __main__ (run the searches of the row-three note first, from this folder)."""
import sys, re, glob, numpy as np
from scipy.optimize import linprog
from nef_tau import curves
from nef_asym import extra
def found(files):
    out = set()
    for f in files:
        for line in open(f):
            m = re.search(r"deg (\d+) m=\(([^)]*)\) K=(\d+)", line)
            if m: out.add((int(m.group(1)), tuple(int(v) for v in m.group(2).split(",")), int(m.group(3))))
    return sorted(out)
def rows(mu, nu, sig, r3, F, withT):
    b3 = 1 - nu; R3 = 6 + r3; out = []
    for c in curves:
        e = extra(c, 0, sig, r3)
        if e is not None: out.append((c[0], np.array(c[1]), e, str(c[2])[:40]))
    if withT and r3 == 1: out.append((4, np.array([0,2,2,2,1,1,0,1,0,0]), min(4*sig, b3), "T"))
    for d, m, K in F:
        KK = max(K, m[R3]); out.append((d, np.array(m), min(KK*sig, b3 + sig*max(m[R3]-1, 0)), f"tangent d{d} m{m} K{K}"))
    return out
def feas(mu, nu, sig, r3, F, withT):
    R = rows(mu, nu, sig, r3, F, withT)
    A = [r[1][1:] for r in R]; b = [r[0]-r[2]-mu*r[1][0] for r in R]
    res = linprog(np.zeros(9), A_ub=A, b_ub=b, A_eq=[[1,1,0,0,0,0,0,0,0],[0,0,1,1,1,0,0,0,0],[0,0,0,0,0,1,1,1,1]], b_eq=[1,1,nu], bounds=[(0,None)]*9, method="highs")
    return res.status == 0
def dual(mu, nu, sig, r3, F, withT):
    R = rows(mu, nu, sig, r3, F, withT)
    A = np.array([r[1][1:] for r in R], float); b = np.array([r[0]-r[2]-mu*r[1][0] for r in R])
    E = np.array([[1,1,0,0,0,0,0,0,0],[0,0,1,1,1,0,0,0,0],[0,0,0,0,0,1,1,1,1]], float); k = len(R)
    res = linprog(np.r_[b, [1,1,nu]], A_ub=-np.hstack([A.T, E.T]), b_ub=np.zeros(9), A_eq=[np.r_[np.ones(k), np.zeros(3)]], b_eq=[1], bounds=[(0,None)]*k+[(None,None)]*3, method="highs")
    print(f"  dual value {res.fun:.4f}")
    for w, r in zip(res.x[:k], R):
        if w > 1e-9: print(f"  {w:.4f} deg {r[0]} m={tuple(int(v) for v in r[1])} 3-adic {r[2]:.3f} {r[3]}")
def thr(mu, nu, r3, F, withT):
    lo, hi = 0.0, 0.5
    for _ in range(30):
        m = (lo+hi)/2; lo, hi = (m, hi) if feas(mu, nu, m, r3, F, withT) else (lo, m)
    return lo
if __name__ == "__main__":
    F1 = found(["r1_small019_d5.txt", "d6_small018.txt", "d6_s0148.txt"]); F0 = found(["r0_s020.txt", "r0_s025.txt", "d6_r0_small019.txt", "d6_r0_s0145.txt"])
    print("r3=1 tangents:", F1); print("r3=0 tangents:", F0)
    for MU, NU in ((0,0.05),(0,0.1),(0,0.2),(0,0.3),(0.05,0.1),(0.05,0.2),(0.1,0.1),(0.1,0.2),(0.1,0.3)):
        print(f"mu {MU} nu {NU}: r3=1 listed {thr(MU,NU,1,[],False):.4f} +T {thr(MU,NU,1,[],True):.4f} +all {thr(MU,NU,1,F1,True):.4f} | r3=0 listed {thr(MU,NU,0,[],False):.4f} +found {thr(MU,NU,0,F0,False):.4f}")
