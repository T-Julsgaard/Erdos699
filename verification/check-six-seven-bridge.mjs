import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const positions = [2, 1, 0];
const profile = [31, 36, 31];
const capacities = [31, 36, 31, 100, 100, 100, 100];
const dot = (a, b) => a.reduce((sum, value, i) => sum + value * b[i], 0);

function grid(weights) {
  return weights.flatMap((row, t) => row.map((w, x) => ({ x, y: t - x, w })));
}

function* subsets(items, size, offset = 0, selected = []) {
  if (size === 0) {
    yield selected;
    return;
  }
  for (let index = offset; index <= items.length - size; index++) {
    yield* subsets(items, size - 1, index + 1, [...selected, items[index]]);
  }
}

function through({ x, y }, { x: u, y: v }) {
  return [y - v, u - x, x * v - u * y];
}

function onLine(line, { x, y }) {
  return dot(line, [x, y, 1]) === 0;
}

function checkExplicitProduct() {
  const axisWeights = [4, 3, 2, 1, 0, 0, 0];
  const degree = 2 * axisWeights.reduce((a, b) => a + b, 0);
  const orders = axisWeights.map((_, t) =>
    Array.from({ length: t + 1 }, (_, x) => axisWeights[x] + axisWeights[t - x]));
  const multiplicities = orders.map((row) => Math.min(...row));
  assert.equal(degree, 20);
  assert.deepEqual(multiplicities, [8, 7, 6, 5, 4, 3, 2]);
  assert.deepEqual(orders[5], [4, 3, 3, 3, 3, 4]);
  assert.deepEqual(orders[6], [4, 3, 2, 2, 2, 3, 4]);
  assert.equal(100 * degree - dot(capacities.slice(0, 6), multiplicities), 114);
  assert.deepEqual(
    positions.map((r) => 100 * degree - dot(capacities.slice(0, 6), multiplicities) +
      capacities[r] * multiplicities[r]),
    [300, 366, 362],
  );
  const constant = 2n ** 8n * 6n ** 4n * 5n ** 3n;
  assert.equal(constant, 41472000n);
  assert.ok(constant ** 50n < 10n ** 425n);
  assert.ok(8n ** 100n < 10n ** 425n);
  console.log("Explicit degree-20 product: row orders, cap exponents and constants checked");
}

function checkStrictSixProfile() {
  const weights = [
    [4960], [2880, 2880], [1121, 2718, 1121], [3635, 4365, 4365, 3635],
    [3394, 2273, 4666, 2273, 3394], [1, 3753, 4246, 4246, 3753, 1],
  ];
  const cover = [
    [[1, 0, 0], 2480], [[0, 1, 0], 2480],
    [[1, 0, -1], 1359], [[0, 1, -1], 1359],
    [[1, 0, -2], 1871], [[0, 1, -2], 1871],
    [[1, 1, -3], 1155], [[1, 1, -4], 924], [[1, 1, -5], 2395],
  ];
  assert.deepEqual(weights.map((row) => row.reduce((a, b) => a + b, 0)),
    capacities.slice(0, 6).map((value) => value * 160));
  const points = grid(weights);
  assert.equal(cover.reduce((sum, [, w]) => sum + w, 0), 15894);
  for (const point of points) {
    const covering = cover.reduce((sum, [line, w]) => sum + (onLine(line, point) ? w : 0), 0);
    assert.ok(point.w > 0 && point.w <= covering);
  }
  const incidences = cover.map(([line]) =>
    points.reduce((sum, p) => sum + (onLine(line, p) ? p.w : 0), 0));
  assert.deepEqual(incidences, [15991, 15991, 15989, 15989, 14398, 14398, 16000, 16000, 16000]);
  console.log("Strict index-six point profile: all 21 weights and nine covering lines checked");
}

function determinant(matrix) {
  const a = matrix.map((row) => row.slice());
  let sign = 1n;
  let previous = 1n;
  for (let k = 0; k < a.length - 1; k++) {
    if (a[k][k] === 0n) {
      const pivot = a.findIndex((row, i) => i > k && row[k] !== 0n);
      if (pivot === -1) return 0n;
      [a[k], a[pivot]] = [a[pivot], a[k]];
      sign = -sign;
    }
    const pivot = a[k][k];
    for (let i = k + 1; i < a.length; i++) {
      for (let j = k + 1; j < a.length; j++) {
        a[i][j] = (pivot * a[i][j] - a[i][k] * a[k][j]) / previous;
      }
    }
    previous = pivot;
  }
  return sign * a.at(-1).at(-1);
}

function quadraticRow({ x, y }) {
  return [x * x, x * y, y * y, x, y, 1].map(BigInt);
}

function checkLowDegreeBoundary() {
  const weights = [
    [62], [36, 36], [31, 0, 31], [65, 35, 35, 65], [6, 61, 66, 61, 6],
    [0, 68, 32, 32, 68, 0], [0, 0, 36, 42, 36, 0, 0],
  ];
  const rowTotals = weights.map((row) => row.reduce((a, b) => a + b, 0));
  assert.deepEqual(rowTotals, [62, 72, 62, 200, 200, 200, 114]);
  const points = grid(weights).filter((p) => p.w > 0);
  const maxWeight = Math.max(...points.map((p) => p.w));
  assert.ok(maxWeight < 200 && 4 * maxWeight < 400);
  let maxLine = 0;
  for (const [a, b] of subsets(points, 2)) {
    const line = through(a, b);
    const sum = points.reduce((s, p) => s + (onLine(line, p) ? p.w : 0), 0);
    maxLine = Math.max(maxLine, sum);
  }
  let maxConic = 0;
  let conicTuples = 0;
  const evaluations = points.map(quadraticRow);
  for (const group of subsets(points, 5)) {
    if ([...subsets(group, 3)].some(([a, b, c]) => onLine(through(a, b), c))) continue;
    const rows = group.map(quadraticRow);
    const coefficients = rows[0].map((_, skip) => (skip % 2 === 0 ? 1n : -1n) *
      determinant(rows.map((row) => row.filter((_, i) => i !== skip))));
    assert.ok(coefficients.some((coefficient) => coefficient !== 0n));
    const sum = evaluations.reduce((total, row, i) => {
      const value = row.reduce((s, entry, j) => s + entry * coefficients[j], 0n);
      return total + (value === 0n ? points[i].w : 0);
    }, 0);
    maxConic = Math.max(maxConic, sum);
    conicTuples++;
  }
  assert.equal(maxLine, 200);
  assert.equal(maxConic, 400);
  assert.equal(conicTuples, 9378);
  console.log("Boundary at 0.57: all lines and 9378 five-point conic tuples checked");
}

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

function fraction(value) {
  const [numerator, denominator = "1"] = String(value).split("/");
  return [BigInt(numerator), BigInt(denominator)];
}

function sum(a, b) {
  const numerator = a[0] * b[1] + b[0] * a[1];
  const denominator = a[1] * b[1];
  const factor = gcd(numerator, denominator);
  return [numerator / factor, denominator / factor];
}

const minus = (a, b) => sum(a, [-b[0], b[1]]);
const scale = (a, b) => [a[0] * BigInt(b), a[1]];

function verifiedJson(directory, suffix, digest) {
  const bytes = readFileSync(join(directory, `erdos_699_index_7_${suffix}.json`));
  assert.equal(createHash("sha256").update(bytes).digest("hex"), digest);
  return JSON.parse(bytes);
}

function checkSevenSources(directory) {
  const original = verifiedJson(directory, "effective",
    "36259c4d1767743986c612846519966cff89e36d39083759dd01bcaa3bc46289");
  const relaxed = verifiedJson(directory, "relaxed_sources",
    "1fdd508c5c2b2ca370497959b68151bc1eb019ff63460df4008fba9d9b2883ee");
  const bounds = verifiedJson(directory, "polynomial_bounds",
    "279fec46c5c28d524f7a0382ad347d6b45bffd45e1137031960877d2491a1542");
  const root = relaxed.forest.find((row) =>
    row.positions.join() === positions.join() && row.vector.join() === "2676,2921,2679");
  const certificate = root.tree.farkas;
  const poly = original.polynomials[47];
  const bound = bounds.polynomial_bounds[47];
  assert.equal(original.polynomials.length, 48);
  assert.equal(poly.name, "poly_coprime_last");
  assert.equal(poly.name, bound.name);
  assert.equal(poly.total_polynomial_degree, 786);
  assert.equal(poly.line_exponents.reduce((total, m) => total + 2 * m, 0) +
    poly.interpolation_degree, 786);
  assert.deepEqual(poly.row_multiplicities, [282, 237, 198, 196, 157, 131, 109]);
  assert.deepEqual(certificate.support, [47, 48, 50, 52]);
  const coefficients = positions.map((r) => poly.row_multiplicities[r]);
  const [multiplier, ...others] = certificate.multipliers.map(fraction);
  for (const [i, m] of coefficients.entries()) {
    assert.deepEqual(minus(scale(multiplier, m), others[i]), [0n, 1n]);
  }
  const baseRhs = 786 - poly.row_multiplicities.slice(3).reduce((a, b) => a + b, 0);
  const height = relaxed.evaluation_height_power_of_ten;
  const low = root.vector.map((v) => v - 1);
  assert.equal(height, 100000000);
  const margin = minus(sum(fraction(baseRhs), fraction(`${bound.coefficient_power_of_ten}/${height}`)),
    fraction(`${dot(coefficients, low)}/10000`));
  const weighted = sum(fraction(0), [margin[0] * multiplier[0], margin[1] * multiplier[1]]);
  assert.deepEqual(weighted, fraction(certificate.weighted_rhs));
  assert.equal(dot(coefficients, profile) - 100 * baseRhs, 4112);
  assert.equal(dot(coefficients, profile) - 100 * (baseRhs + 109), -6788);
  const byPrime = new Map(original.primes.map((p, i) => [p, i]));
  for (const [p, q, a, b] of relaxed.certificate.baseline_edges_scaled) {
    assert.ok(100 * profile[byPrime.get(p)] >= a || 100 * profile[byPrime.get(q)] >= b);
  }
  let least;
  let active = 0;
  for (const { id, hypothesis, certificate: source } of original.sources) {
    if (hypothesis.kind === "ap") {
      const at = (p) => positions[byPrime.get(p)];
      if (hypothesis.endpoints.reduce((s, p) => s + at(p), 0) !== 2 * at(hypothesis.middle)) continue;
    } else {
      assert.equal(hypothesis.kind, "pair");
    }
    active++;
    const positive = source.components.reduce((s, [p, , weight]) => {
      const term = sum(fraction(source.positive_part_intercepts[p]),
        fraction(`${weight * profile[byPrime.get(p)]}/100`));
      return term[0] > 0n ? sum(s, term) : s;
    }, fraction(0));
    const threshold = minus(fraction(source.positive_part_threshold), fraction(relaxed.source_eta[id]));
    const slack = minus(positive, threshold);
    assert.ok(slack[0] > 0n);
    if (!least || minus(slack, least.slack)[0] < 0n) least = { id, slack };
  }
  assert.equal(active, 192);
  assert.equal(least.id, "source_028");
  assert.deepEqual(least.slack, fraction("1362467/100000000"));
  console.log("Pinned index-seven data: exact branch replayed, all 192 active source clauses checked");
}

checkExplicitProduct();
checkStrictSixProfile();
checkLowDegreeBoundary();
if (process.argv[2]) checkSevenSources(process.argv[2]);
