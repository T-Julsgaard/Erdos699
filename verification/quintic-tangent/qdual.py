import sys, pickle
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from qcover import lp, PTS
mu, nu = float(Fr(sys.argv[1])), float(Fr(sys.argv[2])); s = (int(sys.argv[3]), int(sys.argv[4]))
fam = pickle.load(open(f'curves_{s[0]}{s[1]}.pkl', 'rb'))
r = lp(mu, nu, s, fam, False)
print('rho_up', r.x[15])
lam = -r.ineqlin.marginals
for k, l in enumerate(lam[:len(fam)]):
    if l > 1e-7:
        d, m, K, F = fam[k]
        print(f'{l:.4f}  deg {d} K={K} m={m}  F = {sp.factor(F)}')
print('row duals', r.eqlin.marginals)
