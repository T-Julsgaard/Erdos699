"""Rebuild the row-three tangent polynomials T, U, F5, F6 and the quartics V4, W4 from
their multiplicity and contact conditions, and print their expansions.  Needs SymPy."""
import sympy as sp
n,j,N,J=sp.symbols('n j N J')
PTS=[(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(3,1),(3,2),(3,3)]
def solve(d, m, r3, K):
    mons=[(a,b) for a in range(d+1) for b in range(d+1-a)]
    cs=sp.symbols('c0:%d'%len(mons)); F=sum(c*n**a*j**b for c,(a,b) in zip(cs,mons))
    eqs=[]
    for (p,q),mm in zip(PTS,m):
        G=sp.Poly(sp.expand(F.subs({n:N+p,j:J+q},simultaneous=True)),N,J)
        for (al,be),c in G.terms():
            if al+be<mm: eqs.append(c)
    G=sp.Poly(sp.expand(F.subs({n:3,j:J+r3},simultaneous=True)),J)
    for (be,),c in G.terms():
        if be<K: eqs.append(c)
    sol=sp.linsolve(eqs,cs); sol=list(sol)[0]
    free=sorted(set().union(*[s.free_symbols for s in sol]),key=str)
    Fs=sp.expand(F.subs(dict(zip(cs,sol))))
    return Fs, free
def mults(F):
    out=[]
    for p,q in PTS:
        G=sp.Poly(sp.expand(F.subs({n:N+p,j:J+q},simultaneous=True)),N,J); out.append(min(a+b for a,b in G.monoms()))
    return out
for name,d,m,r3,K in [("U",5,(0,2,3,1,2,2,1,0,0,0),0,4),("F5",5,(0,3,2,1,2,2,0,0,0,0),1,4),("F6",6,(0,3,3,1,2,3,0,0,0,0),1,5),("V4",4,(0,2,2,1,1,2,0,0,0,0),1,3),("W4",4,(0,2,2,1,1,2,0,0,0,0),0,3)]:
    F,free=solve(d,m,r3,K)
    print(f"== {name}: free params {free}")
    if len(free)==1:
        F=sp.factor(F.subs(free[0],1)); F=sp.expand(F)
        g=sp.gcd_list([c for c in sp.Poly(F,n,j).coeffs()]); F=sp.expand(F/g)
        print("  F =",F); print("  factor",sp.factor(F))
        print("  mults",mults(F)," F(3,j) =",sp.factor(F.subs(n,3)))
        print("  expansion at (3,r3):",sp.Poly(sp.expand(F.subs({n:N+3,j:J+r3},simultaneous=True)),N,J).as_expr())
