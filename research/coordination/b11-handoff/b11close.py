import json, glob
import numpy as np
PR = (2, 3, 5, 7)
th = []
for f in sorted(glob.glob('b11_theta_*.json')): th += json.load(open(f))
E = []
for f in glob.glob('wide_1*.json'): E += json.load(open(f))['edges']
E += json.load(open(r'C:/Users/T_J/AppData/Local/Temp/erdos699-b9/w14/own/i8_edges_2110.json'))['edges']
print('corners', len(th), 'edges', len(E))
none = sum(1 for r in th if any(v is None for v in r['theta'].values()))
print('corners with some prime unable to help alone:', none)
closable = 0; deficits = []
for r in th:
    v = r['corner']; t = {int(k): x for k, x in r['theta'].items()}
    best = -10**9
    for e in E:
        m = min((a - t[int(p)]) if t[int(p)] is not None else -10**9 for p, a in e['targets'].items())
        best = max(best, m)
    if best >= 0: closable += 1
    else: deficits.append((best, v, t))
print('closable by one edge:', closable, 'of', len(th))
deficits.sort()
print('worst deficits', [(d, v) for d, v, _ in deficits[:5]], 'least', deficits[-1][:2] if deficits else None)
gaps = np.array([[ (t[p] - v[i]) if t[p] is not None else -1 for i, p in enumerate(PR)] for _, v, t in deficits]) if deficits else None
if gaps is not None: print('needed raises theta-v over unclosed corners: min', gaps.min(0), 'median', np.median(gaps, 0), 'max', gaps.max(0))
