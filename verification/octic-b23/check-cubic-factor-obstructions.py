"""Verify the degree-three factor bound for the six symmetric-jet obstructions."""

import json
from itertools import combinations
from pathlib import Path
from runpy import run_path

from flint import fmpz_mat, nmod_mat


def row_choices(grid, incidences, envelope):
    groups = []
    for row in range(7, -1, -1):
        indices = [i for i, (x, y) in enumerate(grid) if x + y == row]
        choices = []
        for size in range(min(3, len(indices)) + 1):
            for support in combinations(indices, size):
                # Each non-row line contains at most one point of this row.
                lines = sum(incidences[i] for i in support)
                value = sum(envelope[i] for i in support)
                choices.append((value, lines, 0, support, None))
                if size <= 2:
                    for double in support:
                        choices.append((value + envelope[double], lines, incidences[double], support, double))
        groups.append(sorted(choices, key=lambda choice: choice[0], reverse=True))
    return groups


def possible_multiplicities(grid, incidences, envelope, limit):
    choices = row_choices(grid, incidences, envelope)
    suffix = [0] * (len(choices) + 1)
    for row in range(len(choices) - 1, -1, -1):
        suffix[row] = suffix[row + 1] + choices[row][0][0]

    def visit(row, one, two, three, value, support, double):
        if row == len(choices):
            yield support, double
            return
        for gain, lines, extra, points, new_double in choices[row]:
            if value + gain + suffix[row + 1] <= limit:
                break
            if three & lines or two & extra or (double is not None and new_double is not None):
                continue
            # The masks record lines with at least one, two and three units
            # of multiplicity, respectively.
            yield from visit(row + 1, one | lines, two | (one & lines) | extra,
                             three | (two & lines) | (one & extra), value + gain,
                             support + points, double if new_double is None else new_double)

    yield from visit(0, 0, 0, 0, 0, (), None)


def interpolation_rows(grid):
    terms = [(a, degree - a) for degree in range(4) for a in range(degree + 1)]
    values = [[x**a * y**b for a, b in terms] for x, y in grid]
    dx = [[a * x**(a - 1) * y**b if a else 0 for a, b in terms] for x, y in grid]
    dy = [[b * x**a * y**(b - 1) if b else 0 for a, b in terms] for x, y in grid]
    return values, dx, dy


def main():
    here = Path(__file__).resolve().parent
    joins = run_path(str(here.parent / "check-octic-72226-joins.py"))
    lines = run_path(str(here / "check-positive-line-obstructions.py"))["line_supports"]
    grid = joins["POINTS"]
    nonrow = [support for support in sorted(lines(grid))
              if len(support) >= 3 and len({sum(grid[i]) for i in support}) > 1]
    incidences = [sum(1 << bit for bit, line in enumerate(nonrow) if i in line) for i in range(len(grid))]
    data = json.loads((here / "positive-line-obstructions.json").read_bytes())
    weights = [entry["weights"] for entry in data["certificates"]]
    envelope = list(map(max, zip(*weights)))
    limit = 3 * data["scale"]
    values, dx, dy = interpolation_rows(grid)
    candidates = checked = 0
    for support, double in possible_multiplicities(grid, incidences, envelope, limit):
        candidates += 1
        if not any(sum(w[i] for i in support) + (0 if double is None else w[double]) > limit for w in weights):
            continue
        matrix = [values[i] for i in support]
        if double is not None:
            matrix.extend((dx[double], dy[double]))
        if nmod_mat(matrix, 1009).rank() != 10:
            assert fmpz_mat(matrix).rank() == 10, (support, double)
        checked += 1
    print(f"{candidates} multiplicity profiles above the envelope threshold, "
          f"{checked} above a weight-three threshold. All {checked} interpolation matrices have full column rank.")


if __name__ == "__main__":
    main()
