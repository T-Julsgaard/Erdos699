"""Exact Bezout certificate that contact cannot exclude column order rho at index five.
Finds x and covering coefficients with a margin, rounds to rationals, and checks:
  row sums of x are exact; every support curve satisfies sum m x + K rho <= d;
  coverage sum_C c_C m_C(p) >= x_p, where the row line through the site covers the site only
  with c_row - rho and has c_row >= rho; and sum_C c_C deg C <= 1.
Writes the certificate to cert_<label>.json.  Usage: py qcert.py mu nu t0 r0 rho label"""
import sys, json, pickle
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from qcover import PTS
mu, nu = Fr(sys.argv[1]), Fr(sys.argv[2]); s = (int(sys.argv[3]), int(sys.argv[4])); rho = Fr(sys.argv[5])
si = PTS.index(s); beta = 1 - mu if s[0] == 0 else 1 - nu
fam = pickle.load(open(f'curves_{s[0]}{s[1]}.pkl', 'rb'))
rowk = [k for k, c in enumerate(fam) if c[0] == 1 and all((c[1][i] >= 1) == (PTS[i][0] == s[0]) for i in range(15))][0]
nC = len(fam); nv = 15 + nC + 1          # x, c, eps
A, b = [], []
def Kc(k): d, m, K, F = fam[k]; return min(K, d) if m[si] else 0
for k, (d, m, K, F) in enumerate(fam):
    if k == rowk: continue
    isrow = all(len({m[i] for i in range(15) if PTS[i][0] == t}) == 1 for t in range(5))   # depends on row sums only
    row = [0.0] * nv; row[:15] = m; row[-1] = 0 if isrow else 1; A.append(row); b.append(float(d - Kc(k) * rho))
for i in range(15):
    row = [0.0] * nv; row[i] = 1; row[-1] = 1
    for k in range(nC): row[15 + k] = -fam[k][1][i]
    A.append(row); b.append(float(-rho) if i == si else 0.0)
row = [0.0] * nv; row[15 + rowk] = -1; row[-1] = 1; A.append(row); b.append(float(-rho))
row = [0.0] * nv
for k in range(nC): row[15 + k] = fam[k][0]
row[-1] = 1; A.append(row); b.append(1.0)
Aeq = [[1.0 if p[0] == t else 0.0 for p in PTS] + [0.0] * (nC + 1) for t in range(5)]
beq = [float(v) for v in (mu, nu, 1, 1, 1)]
res = linprog([0.0] * (nv - 1) + [-1.0], A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * (nv - 1) + [(None, 1)], method='highs')
assert res.status == 0, res.message
eps = res.x[-1]; print('margin', eps)
assert eps > 1e-5
D = 10 ** 6
x = [Fr(round(v * D), D) for v in res.x[:15]]
for t, tot in enumerate((mu, nu, 1, 1, 1)):
    idx = [i for i, p in enumerate(PTS) if p[0] == t]
    x[idx[-1]] = tot - sum(x[i] for i in idx[:-1])
assert x[0] == mu and all(v >= 0 for v in x)
c = [Fr(round(v * D), D) for v in res.x[15:15 + nC]]
# exact checks
for k, (d, m, K, F) in enumerate(fam):
    if c[k] == 0: continue
    lhs = sum(mi * xi for mi, xi in zip(m, x)) + (beta if k == rowk else Kc(k) * rho)
    assert lhs <= d, ('support curve', k)
assert c[rowk] >= rho
for i in range(15):
    cov = sum(c[k] * fam[k][1][i] for k in range(nC)) - (rho if i == si else 0)
    assert cov >= x[i], ('coverage', i)
tot = sum(c[k] * fam[k][0] for k in range(nC)); assert tot <= 1
supp = [k for k in range(nC) if c[k]]
print(f'exact certificate: rho = {rho}, {len(supp)} support curves, total {float(tot):.6f}')
json.dump({'mu': str(mu), 'nu': str(nu), 'site': s, 'rho': str(rho), 'x': [str(v) for v in x],
           'support': [{'deg': fam[k][0], 'F': str(fam[k][3]), 'mult': fam[k][1], 'contact': Kc(k), 'c': str(c[k])} for k in supp]},
          open(f'cert_{sys.argv[6]}.json', 'w'), indent=1)
