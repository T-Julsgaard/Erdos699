"""B12: the 67376 Pade edges with certified content premises.
For each edge of `w14/own/i8_edges_67376_all98.json`, take M0' = the least m from which content-certificate.py
certified log D_m >= G m (content-67376.json, same order as the edges), and recheck the edge's endpoint inequalities
exactly as verification/check-octic-67376-edges.py does, with M0' in place of the recorded M0: the large-m condition
M0' Omega > log(20000 kappa), the small-m condition 2 log(2^10^6) > (M0'+1) Z, and every target margin.
The height is a parameter: the edges are used only above the class's finite range, so HEIGHT_BITS may be any bound
below which bad rows are excluded (B9 used 10^6; Chhoda's range at index eight is 1698583). For each failing edge the
script also reports the least height in bits (to 1000) at which it passes.
Usage (repository root): python verification/octic-b12/check-edges.py W14_PATH [HEIGHT_BITS]"""
import json, sys
from fractions import Fraction as Q
from pathlib import Path
from flint import arb, ctx
sys.path.insert(0, "verification")
from octic_squarecentre import content_premise, endpoint, factor
CENTRE = {5, 7}
ctx.prec = 384
edges = json.loads((Path(sys.argv[1]) / "own/i8_edges_67376_all98.json").read_text())["edges"]
cert = json.load(open("verification/octic-b12/content-67376.json"))["results"]
active = {r["edge"] for r in json.load(open("verification/octic-b12/active-shapes.json"))["shapes"]}
assert len(cert) == len(edges) == 1363 and len(active) == 933
HB = int(sys.argv[2]) if len(sys.argv) > 2 else 1_000_000
height_log = HB * arb(2).log()
def passes(edge, M, hl):
    G = Q(edge["G"]); b = endpoint(edge["P"], edge["Q"], tuple(edge["shape"]), G)
    good = b.omega > 0 and b.z > 0 and M * b.omega - b.log_large_bound > 0 and 2 * hl - (M + 1) * b.z > 0
    for p_text, t in edge["targets"].items():
        p = int(p_text); ordinary = 2 * t - 9998 if p in CENTRE else t
        margin, small = b.target_margins(p, ordinary, M, hl)
        good = good and margin > 0 and small > 0
    return good
ok, raised, failed, need = [], [], [], {}
for i, (edge, c) in enumerate(zip(edges, cert)):
    assert c["shape"] == edge["shape"] and c["G"] == edge["G"] and c.get("M0", edge["M0"]) == edge["M0"]
    if c["status"] != "PASS": failed.append((i, "content not certified")); continue
    M = c["M0_certified"]; assert M >= edge["M0"]
    assert Q(edge["G"]) == content_premise(*edge["shape"])
    if not passes(edge, M, height_log):
        lo, hi = HB, 2 * HB
        while not passes(edge, M, hi * arb(2).log()): lo, hi = hi, 2 * hi
        while hi - lo > 1000:
            mid = (lo + hi) // 2
            if passes(edge, M, mid * arb(2).log()): hi = mid
            else: lo = mid
        need[i] = hi; failed.append((i, f"fails at M0'={M}; passes from height 2^{hi}")); continue
    (raised if M > edge["M0"] else ok).append(i)
fa = [i for i, _ in failed if i in active]
print(f"{len(ok)} edges hold at the recorded M0, {len(raised)} hold with a raised M0' ({sum(i in active for i in raised)} active), "
      f"{len(failed)} fail ({len(fa)} active)")
for i, why in failed: print("  edge", i, edges[i]["shape"], "active" if i in active else "inactive", why)
if need: print(f"all edges pass above 2^{max(need.values())} (active ones above 2^{max([need[i] for i in fa] or [HB])})")
json.dump({"height_bits": HB, "ok": ok, "raised": raised, "failed": [i for i, _ in failed], "failed_active": fa,
           "height_needed": need}, open(f"verification/octic-b12/edges-status-{HB}.json", "w"))
