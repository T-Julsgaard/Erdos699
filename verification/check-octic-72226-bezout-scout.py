"""Numerical line-and-conic Bézout cover at the hard 72226 corner.

Run with NumPy and SciPy. Conic discovery uses rounded determinants and checks
the found null vectors directly. The LP values are numerical; infeasibility
of other Bézout combinations or of an all-degree polynomial bound does not
follow from this scout.
"""

from itertools import combinations, islice

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack


POINTS = [(x, row - x) for row in range(8) for x in range(row + 1)]
GAINS = np.array([196, 236, 4503, 10000, 10000, 10000, 10000, 10000]) / 10000


def line_masks():
    masks = set()
    for (p, q), (r, s) in combinations(POINTS, 2):
        masks.add(sum(1 << i for i, (x, y) in enumerate(POINTS) if (x - p) * (s - q) == (y - q) * (r - p)))
    return sorted(masks)


def conic_masks(bits):
    monomials = np.array([(x*x, x*y, y*y, x, y, 1) for x, y in POINTS], dtype=np.int64)
    subsets = combinations(range(len(POINTS)), 5)
    masks = set()
    while indices := list(islice(subsets, 12000)):
        matrix = monomials[np.array(indices)]
        cofactors = []
        for cut in range(6):
            square = matrix[:, :, [j for j in range(6) if j != cut]]
            cofactors.append((-1)**cut * np.rint(np.linalg.det(square)).astype(np.int64))
        coefficients = np.array(cofactors).T
        assert not np.einsum("ijk,ik->ij", matrix, coefficients).any()
        a, b, c, d, e, f = coefficients.T
        determinant = 4*a*c*f - a*e*e - b*b*f + b*d*e - c*d*d
        nonsingular = coefficients[determinant != 0]
        masks.update(np.unique((nonsingular @ monomials.T == 0) @ bits).tolist())
    return sorted(masks)


def cover_cost(incidence, costs, rows):
    """Use point weights U induced by the auxiliary curves.

    Require U to satisfy the degree inequality for every tested curve, which
    in particular checks every curve selected in the auxiliary combination.
    """
    count, point_count = incidence.shape
    a_ub = vstack((hstack((csr_matrix((count, count)), incidence)),
                   hstack((csr_matrix((len(GAINS), count)), -rows))), format="csr")
    a_eq = hstack((incidence.T, -eye(point_count)), format="csr")
    result = linprog(np.r_[costs, np.zeros(point_count)], A_ub=a_ub, b_ub=np.r_[costs, -GAINS],
                     A_eq=a_eq, b_eq=np.zeros(point_count), bounds=(0, None), method="highs")
    assert result.success, result.message
    return result.fun


def main():
    bits = 1 << np.arange(len(POINTS), dtype=np.int64)
    lines, conics = line_masks(), conic_masks(bits)
    incidence = csr_matrix(((np.array(lines + conics)[:, None] & bits) != 0).astype(float))
    rows = csr_matrix([[int(x + y == t) for x, y in POINTS] for t in range(8)], dtype=float)
    costs = np.r_[np.ones(len(lines)), np.full(len(conics), 2)]
    line_cost = cover_cost(incidence[:len(lines)], costs[:len(lines)], rows)
    conic_cost = cover_cost(incidence, costs, rows)
    relaxed = linprog(costs, A_ub=-(rows @ incidence.T), b_ub=-GAINS, bounds=(0, None), method="highs")
    assert relaxed.success, relaxed.message
    print(f"{len(lines)} line incidence patterns, {len(conics)} nonsingular conic incidence patterns")
    print(f"Auxiliary degree costs: lines {line_cost:.10f}, lines and conics {conic_cost:.10f}, "
          f"lines and conics without support constraints {relaxed.fun:.10f}; a certificate needs cost at most 1.")


if __name__ == "__main__":
    main()
