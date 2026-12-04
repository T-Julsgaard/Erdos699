import sys, numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Fr
from nef_tau import curves
from nef_asym import extra
mu, nu, tau = [float(Fr(a)) for a in sys.argv[1:4]]
al2 = 1 - mu
rows = [(c[0], np.array(c[1]), extra(c, tau, 0, 0), c[2]) for c in curves if extra(c, tau, 0, 0) is not None]
# Q: mult (1,2,2,1,2,1,0,0,0,0), deg 4, 2-adic min(4 tau, al2)
rows.append((4, np.array([1,2,2,1,2,1,0,0,0,0]), min(4*tau, al2), "Q"))
A = np.array([r[1][1:] for r in rows], float); b = np.array([r[0]-r[2]-mu*r[1][0] for r in rows])
E = np.array([[1,1,0,0,0,0,0,0,0],[0,0,1,1,1,0,0,0,0],[0,0,0,0,0,1,1,1,1]], float); f = np.array([1,1,nu])
k = len(rows)
res = linprog(np.r_[b, f], A_ub=-np.hstack([A.T, E.T]), b_ub=np.zeros(9), A_eq=[np.r_[np.ones(k), np.zeros(3)]], b_eq=[1],
              bounds=[(0,None)]*k+[(None,None)]*3, method="highs")
print("dual value (negative = excluded)", res.fun)
for w, r in zip(res.x[:k], rows):
    if w > 1e-9: print(f"{w:.4f} deg {r[0]} {tuple(int(v) for v in r[1])} {r[3]}")
