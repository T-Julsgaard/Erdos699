"""Asymmetric splits.  Upper threshold: largest (tau, sigma) for which some x
satisfies every listed curve inequality (feasibility LP in x).  Lower threshold:
largest value with a Bezout certificate at the LP's x (as in nef_tau)."""
import sys
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr
from nef_tau import curves

N_LINE = (1, np.array([1, 0, 0, 0, 0, 0, 0, 0, 0, 0]))


def extra(c, tau, sig, r3):
    d, mv, F, o0, o3 = c
    if o3[r3] == 99:          # the row line n = 3 is neutral
        return None
    return tau * min(o0, d) + sig * min(o3[r3], d)


def feasible_x(mu, nu, tau, sig, r3, center=True):
    # variables x[1..9]; x[0] = mu fixed. maximise the minimum slack (centre of region)
    A_ub, b_ub = [], []
    for c in curves:
        e = extra(c, tau, sig, r3)
        if e is None:
            continue
        d, mv = c[0], c[1]
        # mv[1:].x + slack <= d - e - mu*mv[0]
        A_ub.append(list(mv[1:]) + [1.0]); b_ub.append(d - e - mu * mv[0])
    A_eq = [[1, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 1, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 1, 1, 1, 0]]
    b_eq = [1, 1, nu]
    cost = [0] * 9 + [-1.0]
    res = linprog(cost, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=[(0, None)] * 9 + [(None, 1)], method="highs")
    if res.status != 0:
        return None, None
    return np.concatenate([[mu], res.x[:9]]), res.x[9]


def certified(x, tau, sig, r3):
    use = []
    for c in curves:
        e = extra(c, tau, sig, r3)
        if e is None:
            use.append((c[0], c[1])); continue
        if x @ c[1] + e > c[0] + 1e-9:
            return False
        use.append((c[0], c[1]))
    use.append(N_LINE)
    A = np.array([mv for _, mv in use], dtype=float).T
    cost = np.array([d for d, _ in use], dtype=float)
    res = linprog(cost, A_ub=-A, b_ub=-x, bounds=(0, None), method="highs")
    return res.status == 0 and res.fun + tau + sig <= 1 + 1e-9


def bisect(pred):
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pred(mid) else (lo, mid)
    return lo


if __name__ == "__main__":
    mu = float(Fr(sys.argv[1])); nu = float(Fr(sys.argv[2]))
    for label, share in (("tau", 1.0), ("sigma", 0.0)):
        for r3 in range(4):
            up = bisect(lambda s: feasible_x(mu, nu, s * share, s * (1 - share), r3)[1] is not None
                        and feasible_x(mu, nu, s * share, s * (1 - share), r3)[1] >= -1e-12)
            # lower: certificate at the centre x of the feasible region for a slightly smaller value
            def cert(s):
                x, sl = feasible_x(mu, nu, s * share, s * (1 - share), r3)
                return x is not None and sl >= -1e-12 and certified(x, s * share, s * (1 - share), r3)
            lowv = bisect(cert)
            x, _ = feasible_x(mu, nu, lowv * share, lowv * (1 - share), r3)
            print(f"{label} only, r3={r3}: curve bound {up:.4f}, certified {lowv:.4f}, x={np.round(x, 4)}")
