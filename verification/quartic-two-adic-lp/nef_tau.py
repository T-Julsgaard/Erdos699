"""Largest tau + sigma for which a symmetric split x keeps every polynomial
inside its degree budget, using a Bezout certificate.

Two-adic: v_2(F(n,j)) from monomial orders at the origin, weights n:alpha_2, j:tau.
For F not divisible by n this is at most tau * ord_{J=0} F(0,J) <= tau * deg F.
Three-adic: at (3, r3), weights (n-3): beta_3, (j-r3): sigma; at most sigma*deg F.
Certificate: curves C with lambda_C, sum lambda deg <= 1 - s, coverage >= x, and
each support curve has x.m(C) + tau*ord0(C) + sigma*ord3(C) <= deg C."""
import pickle, sys
import numpy as np
import sympy as sp
from scipy.optimize import linprog
from fractions import Fraction as Fr

n, j = sp.symbols("n j")
found = pickle.load(open("curves2.pkl", "rb"))
curves = []
for (d, mv), F in found.items():
    E = sp.sympify(F)
    o0 = sp.Poly(sp.expand(E.subs(n, 0)), j)
    ord0 = min(m[0] for m in o0.monoms()) if not o0.is_zero else 99
    ord3 = []
    for r in range(4):
        P = sp.Poly(sp.expand(E.subs({n: 3, j: j + r}, simultaneous=True)), j)
        ord3.append(min(m[0] for m in P.monoms()) if not P.is_zero else 99)
    curves.append((d, np.array(mv), F, ord0, ord3))


def xvec(mu, nu, y, z):
    c = nu / 2 - z
    return np.array([mu, .5, .5, y, 1 - 2 * y, y, z, c, c, z])


def certified(x, tau, sig, r3):
    """Is there a certificate for (x, tau, sigma at label r3)?"""
    use = []
    for d, mv, F, o0, o3 in curves:
        extra = tau * min(o0, d) + sig * min(o3[r3], d)
        if x @ mv + extra > d + 1e-12:
            if (x @ mv + extra) > d + 1e-12 and (o0 < 99 and o3[r3] < 99):
                return False  # this curve itself is excluded-type: violates
            continue
        use.append((d, mv))
    # line n (origin) neutral; allow it in the support
    use.append((1, np.array([1, 0, 0, 0, 0, 0, 0, 0, 0, 0])))
    A = np.array([mv for _, mv in use], dtype=float).T
    cost = np.array([d for d, _ in use], dtype=float)
    res = linprog(cost, A_ub=-A, b_ub=-x, bounds=(0, None), method="highs")
    return res.status == 0 and res.fun + tau + sig <= 1 + 1e-12


def threshold(mu, nu, ratio, r3, grid=40):
    """max t such that tau = t*ratio, sigma = t*(1-ratio) is certified for some symmetric x."""
    best = (0, None)
    for iy in range(grid + 1):
        y = 0.5 * iy / grid
        for iz in range(grid + 1):
            z = (nu / 2) * iz / grid
            x = xvec(mu, nu, y, z)
            if not certified(x, 0, 0, r3):
                continue
            lo, hi = 0.0, 1.0
            for _ in range(30):
                mid = (lo + hi) / 2
                if certified(x, mid * ratio, mid * (1 - ratio), r3):
                    lo = mid
                else:
                    hi = mid
            if lo > best[0]:
                best = (lo, (y, z))
    return best


if __name__ == "__main__":
    mu = float(Fr(sys.argv[1])); nu = float(Fr(sys.argv[2]))
    for ratio in (1.0, 0.0, 0.5):
        for r3 in (0, 1):
            t, yz = threshold(mu, nu, ratio, r3)
            print(f"tau share {ratio}: r3={r3}: certified up to tau+sigma = {t:.4f} at (y,z)={yz}")
