"""Joint LP in (x, lambda): x satisfies every listed curve inequality, lambda covers x
with total degree <= 1, line n=0 weight >= tau, line n=3 weight >= sigma.
Feasible => certificate (barrier) at (tau, sigma).  The listed-curve LP alone gives the
upper threshold."""
import sys, numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr
from nef_tau import curves
from nef_asym import extra, bisect

def joint(mu, nu, tau, sig, r3, ret=False):
    cons = [c for c in curves if extra(c, tau, sig, r3) is not None]
    sup = [(c[0], c[1], c[2]) for c in cons] + [(1, np.array([1,0,0,0,0,0,0,0,0,0]), "n"), (1, np.array([0,0,0,0,0,0,1,1,1,1]), "n - 3")]
    k = len(sup); nx = 9
    A_ub, b_ub = [], []
    for c in cons:   # x constraints
        A_ub.append(list(c[1][1:]) + [0]*k); b_ub.append(c[0] - extra(c, tau, sig, r3) - mu*c[1][0])
    M = np.array([mv for _, mv, _ in sup], float).T   # 10 x k
    # coverage: x_P - sum lam mult <= 0 ; for P=0: mu - ... <= 0
    # The line n carries tau and the line n - 3 carries sigma along their contact
    # point; only the excess lambda - tau (lambda - sigma) may cover that point.
    R3P = 6 + r3
    for P in range(10):
        row = [0]*nx + list(-M[P])
        rhs = 0.0
        if P == 0: rhs -= tau
        if P == R3P: rhs -= sig
        if P == 0: A_ub.append(row); b_ub.append(-mu + rhs)
        else:
            row[P-1] = 1; A_ub.append(row); b_ub.append(rhs)
    A_ub.append([0]*nx + [d for d,_,_ in sup]); b_ub.append(1)
    A_eq = [[1,1,0,0,0,0,0,0,0]+[0]*k,[0,0,1,1,1,0,0,0,0]+[0]*k,[0,0,0,0,0,1,1,1,1]+[0]*k]
    bounds = [(0,None)]*nx + [(0,None)]*(k-2) + [(tau,None),(sig,None)]
    res = linprog(np.zeros(nx+k), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1,1,nu], bounds=bounds, method="highs")
    if ret: return res, sup
    return res.status == 0

def upper(mu, nu, tau, sig, r3):
    cons = [c for c in curves if extra(c, tau, sig, r3) is not None]
    A_ub = [list(c[1][1:]) for c in cons]; b_ub = [c[0]-extra(c,tau,sig,r3)-mu*c[1][0] for c in cons]
    res = linprog(np.zeros(9), A_ub=A_ub, b_ub=b_ub, A_eq=[[1,1,0,0,0,0,0,0,0],[0,0,1,1,1,0,0,0,0],[0,0,0,0,0,1,1,1,1]], b_eq=[1,1,nu], bounds=[(0,None)]*9, method="highs")
    return res.status == 0

if __name__ == "__main__":
    mu = float(Fr(sys.argv[1])); nu = float(Fr(sys.argv[2]))
    for label, share in (("tau", 1.0), ("sigma", 0.0)):
        for r3 in range(4):
            lo = bisect(lambda s: joint(mu, nu, s*share, s*(1-share), r3))
            up = bisect(lambda s: upper(mu, nu, s*share, s*(1-share), r3))
            print(f"{label} only, r3={r3}: certified {lo:.4f}  listed-curve bound {up:.4f}")
