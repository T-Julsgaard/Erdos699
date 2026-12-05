"""B21: exact integer recheck of cover.json. For every covered corner z (1e-4 units) and its column (row multiplicities
m, column degree d), check 10^4 * sum_r m_r c_r(z) - 10^4 * d > 0 with integer capacities
10^4 c_r = max(0, 10^4 - sum_{p: r_p = r} (10^4 - z_p)), and that each column file records a surjective jet matrix.
Usage (repository root): python verification/octic-b21/check-cover.py"""
import json
fr = json.load(open("verification/octic-72226/remaining-corners.json"))["open_corners"]
rows = [2, 1, 1, 0]
cov = json.load(open("verification/octic-b21/cover.json"))["covered"]
cols = {}
for k, v in cov.items():
    b = v["by"]
    if b not in cols:
        c = json.load(open(f"verification/octic-b21/columns/{b}.json")); assert c["surjective"] and c["rank"] == c["symmetric_conditions"]
        cols[b] = c
    c = cols[b]; z = fr[int(k)]
    cap = [max(0, 10000 - sum(10000 - x for r, x in zip(rows, z) if r == t)) for t in range(8)]
    g = sum(m * q for m, q in zip(c["row_multiplicities"], cap)) - 10000 * c["column_degree"]
    assert g > 0, (k, g)
print(f"{len(cov)} corners covered by {len(cols)} surjective columns; every gain is a positive integer in 1e-4 units")
