"""Bounded experiment: float log2|det| of a maximal minor of the symmetric jet matrix at corner 1175 versus the
Hadamard bounds. Run from the repository root: python verification/octic-b18/logdet-vs-hadamard.py T"""
import sys, os, json, math
import numpy as np
sys.argv=['x','1175',sys.argv[1],'0','norank']
src=open('verification/octic-b18/jet-rank-sym.py').read().replace('if NORANK: sys.exit(0)','').split('M = flint.nmod_mat(need')[0]
__file__=os.path.abspath('verification/octic-b18/jet-rank-sym.py')
exec(src)
# float jet matrix with log-scaled entries: build exact via python ints -> float (entries < 8^DG fit float64 for DG<=330)
from math import comb as C
rowsL=[]
for i in OFF+DIA:
    x0,y0=PTS[i]
    for a_ in range(R[i]):
        for b_ in range(R[i]-a_):
            if x0==y0 and b_<a_: continue
            r=[]
            for (u,v) in mons:
                def one(u,v):
                    if u<a_ or v<b_: return 0.0
                    return float(C(u,a_)*C(v,b_)*x0**(u-a_)*y0**(v-b_))
                r.append(one(u,v) if u==v else one(u,v)+one(v,u))
            rowsL.append(r)
A=np.array(rowsL)
had_rows=np.sum(np.log2(np.linalg.norm(A,axis=1)))
# square minor: drop the last (len(mons)-need) monomial columns (highest degree)
B=A[:, :need]
sign,ld=np.linalg.slogdet(B)
colhad=np.sum(np.log2(np.linalg.norm(B,axis=0)))
print(f"t={sys.argv[2] if False else ''} rows {A.shape}: Hadamard(rows) {had_rows:.3e} bits, Hadamard(cols of minor) {colhad:.3e} bits, float log2|det minor| {ld/math.log(2):.3e} (sign {sign})")
