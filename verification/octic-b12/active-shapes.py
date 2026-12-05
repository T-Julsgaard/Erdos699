"""B12: the active edges of the 67376 frontier derivation and their Pade shapes.
Replays the branching of check-octic-67376-edges.py (record frontier for rows (0,2,1,1), then every edge of
i8_edges_67376_all98.json in file order) and lists the shapes (c,d,e) with the content rates G of the edges that change
the frontier. Usage (repository root): python verification/octic-b12/active-shapes.py W14_PATH"""
import json, sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
sys.path.insert(0, "verification")
from octic_squarecentre import PRIMES, content_premise
W = Path(sys.argv[1])
edges = json.loads((W / "own/i8_edges_67376_all98.json").read_text())["edges"]
rec = [r for r in json.loads((W / "weighted89_eight_squarecenter_certified_frontier.json").read_text())["by_rows"] if r["rows"] == [0, 2, 1, 1]][0]
def minimal(vectors):
    a = np.unique(vectors, axis=0); keep = np.ones(len(a), bool)
    for i in range(0, len(a), 1000):
        block = a[i:i + 1000]
        below = (a[None, :, :] <= block[:, None, :]).all(2); equal = (a[None, :, :] == block[:, None, :]).all(2)
        keep[i:i + len(block)] = ~(below & ~equal).any(1)
    return a[keep]
cur = minimal(np.array(rec["frontier"], dtype=np.int64)); active = []
for ed in edges:
    tg = [(PRIMES.index(int(p)), a) for p, a in ed["targets"].items()]
    sat = np.zeros(len(cur), bool)
    for k, a in tg: sat |= cur[:, k] >= a
    if sat.all(): continue
    active.append(ed); parts = [cur[sat]]
    for k, a in tg:
        r = cur[~sat].copy(); r[:, k] = a; parts.append(r)
    cur = minimal(np.concatenate(parts))
assert len(active) == 933 and len(cur) == 19335
for ed in active: assert Q(ed["G"]) == content_premise(*ed["shape"])
idx = [i for i, ed in enumerate(edges) if any(ed is a for a in active)]
out = [{"edge": i, "shape": edges[i]["shape"], "G": edges[i]["G"], "M0": edges[i]["M0"]} for i in idx]
json.dump({"edges": len(out), "shapes": out}, open("verification/octic-b12/active-shapes.json", "w"), indent=0)
S = [ed["shape"][0] + ed["shape"][2] for ed in active]
print(f"{len(active)} active edges (file indices in active-shapes.json), S = c+e in [{min(S)}, {max(S)}], "
      f"M0 values {sorted({ed['M0'] for ed in active})}; every G is 49/50 of the rate to 30S, floored to 1/1000")
