"""Row-zero (two-adic) thresholds with Q and the sextic R added to the listed curves,
and the excluding combination (dual LP) at a given tau.
Usage: py dualR.py mu nu tau"""
import sys, numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr
from nef_tau import curves
from nef_asym import extra

QM = np.array([1, 2, 2, 1, 2, 1, 0, 0, 0, 0])   # Q: degree 4, contact 4 at the origin
RM = np.array([1, 3, 3, 2, 2, 2, 0, 1, 1, 0])   # R: degree 6, contact 6 at the origin


def rows(mu, tau, withQ=True, withR=True):
    al2 = 1 - mu
    out = [(c[0], np.array(c[1]), extra(c, tau, 0, 0), str(c[2])[:50]) for c in curves if extra(c, tau, 0, 0) is not None]
    if withQ: out.append((4, QM, min(4 * tau, al2), "Q"))
    if withR: out.append((6, RM, min(6 * tau, al2), "R"))
    return out


def dual(mu, nu, R_):
    A = np.array([r[1][1:] for r in R_], float); b = np.array([r[0] - r[2] - mu * r[1][0] for r in R_])
    E = np.array([[1,1,0,0,0,0,0,0,0],[0,0,1,1,1,0,0,0,0],[0,0,0,0,0,1,1,1,1]], float); k = len(R_)
    return linprog(np.r_[b, [1, 1, nu]], A_ub=-np.hstack([A.T, E.T]), b_ub=np.zeros(9),
                   A_eq=[np.r_[np.ones(k), np.zeros(3)]], b_eq=[1],
                   bounds=[(0, None)] * k + [(None, None)] * 3, method="highs")


def threshold(mu, nu, withQ=True, withR=True):
    lo, hi = 0.0, 0.5
    for _ in range(30):
        t = (lo + hi) / 2
        ok = dual(mu, nu, rows(mu, t, withQ, withR)).fun > -1e-12
        lo, hi = (t, hi) if ok else (lo, t)
    return lo


if __name__ == "__main__":
    mu, nu, tau = [float(Fr(a)) for a in sys.argv[1:4]]
    R_ = rows(mu, tau)
    res = dual(mu, nu, R_)
    print("dual value (negative = excluded)", res.fun)
    for w, r in zip(res.x[:len(R_)], R_):
        if w > 1e-9: print(f"{w:.4f} deg {r[0]} m={tuple(int(v) for v in r[1])} 2-adic {r[2]:.3f} {r[3]}")
    print("threshold: listed", threshold(mu, nu, False, False), " with Q", threshold(mu, nu, True, False),
          " with Q and R", threshold(mu, nu))
