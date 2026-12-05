"""Gauge of the joint (block-adjusted) clause vs the disjunction at the 72226 bad corners (bounded experiment).
Exclusion if exists y>=0: y*Z - S(y) > 2 and y*Omega > S(y), S(y) = sum_r (y*K_r - w_r)_+, w_r = c_r*(1 - z_r),
c_r = 2 for centre primes {3,5} (row n-1 squared), 1 for outer {2,7}. Constants kappa, K_Q ignored (screen only).
For each corner v, edge and seed prime p: t_p = least raise of z_p (others fixed) leaving the excluded set;
compare with the LP single-coordinate thresholds theta_p from the B11 handoff."""
import json, math, glob
import numpy as np
exec(open('gen72226.py').read().split("if __name__ == '__main__':")[0])
PR = (2, 3, 5, 7)
def consts(P, Q, shape):
    left, right = factor(P), factor(Q); c, d, e = shape; S_, h = c + e, c + e - d; x, y, z = e, c - d, d
    G = floor(rate(c, d, e) * 1000) / 1000 * 0.98; eta = 1.0 / P
    ent = S_ * log(S_) - sum(t * log(t) for t in (x, y, z))
    def mode(a, b, r):
        K = a * (1 + r) + z + b * r; m = (K - math.sqrt(K * K - 4 * r * S_ * a)) / (2 * r * S_)
        return a * log(m) + z * log(1 - m) + b * log(1 - r * m)
    lq = mode(y, x, 1 - eta); le = mode(x, y, eta)
    omega = (h - e) * log(P) - ent - lq + G; Z = c * log(Q) + (h - y) * log(P) - ent - le + G
    K = {p: (h if p in left else c) * k * log(p) for p, k in (left | right).items()}
    return omega, Z, K
def excluded(zv, omega, Z, K):
    w = {p: (2 if p in CENTRE else 1) * (1 - zv[PR.index(p)] / 10000) for p in K}
    ys = sorted({w[p] / K[p] for p in K} | {0.0})
    cand = set(ys)
    # also points where y*Omega = S(y) on each linear piece
    for i in range(len(ys)):
        lo = ys[i]; hi = ys[i + 1] if i + 1 < len(ys) else lo * 4 + 10
        act = [p for p in K if w[p] / K[p] <= lo + 1e-15]
        a = omega - sum(K[p] for p in act); b = sum(w[p] for p in act)   # y*Omega - S = a*y + b
        if a < 0 and b > 0: cand.add(min(hi, b / -a))
        cand.add(hi)
    for yv in cand:
        S = sum(max(0.0, yv * K[p] - w[p]) for p in K)
        if yv * Z - S > 2 + 1e-12 and yv * omega > S - 1e-12: return True
    return False
th = json.load(open('C:/Users/T_J/Documents/GitHub/Research/Erdos699/research/coordination/b11-handoff/theta.json'))['corners']
E = json.load(open('C:/Users/T_J/Documents/GitHub/Research/Erdos699/research/coordination/b11-handoff/wide-edges.json'))['edges']
E += json.load(open('C:/Users/T_J/AppData/Local/Temp/erdos699-b9/w14/own/i8_edges_2110.json'))['edges']
C = [(consts(e['P'], e['Q'], tuple(e['shape'])), e) for e in E]
dis_ok = joint_ok = 0; deficits = []
for r in th:
    v = r['corner']; tht = {int(k): x for k, x in r['theta'].items()}
    best = -10 ** 9
    for (om, Z, K), e in C:
        if not excluded(v, om, Z, K): continue
        worst = 10 ** 9
        for p in K:
            k = PR.index(p); lo, hi = v[k], 10000
            while hi - lo > 2:
                mid = (lo + hi) // 2; z2 = list(v); z2[k] = mid
                if excluded(z2, om, Z, K): lo = mid
                else: hi = mid
            worst = min(worst, hi - tht[p])
        best = max(best, worst)
    deficits.append(best)
    if best >= 0: joint_ok += 1
d = np.array(deficits)
print('72226 corners', len(th), 'edges', len(C), '| axis gauge with joint clauses: corners whose every seed-prime exit reaches theta:', joint_ok,
      '| best margin min', d.min(), 'median', int(np.median(d)), 'max', d.max())
