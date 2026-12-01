import assert from "node:assert/strict";

const profiles = [[10, 40, 100, 100, 100], [13, 34, 100, 100, 100]];
const dot = (a, b) => a.reduce((sum, x, i) => sum + x * b[i], 0);

function centered(shift) {
  return [2, (x, y) => Number(x === shift) + Number(y === shift)];
}

function line(a, b, c) {
  return [1, (x, y) => Number(a * x + b * y + c === 0)];
}

function conic(a, b, c, d) {
  return [2, (x, y) => {
    const n = x + y;
    if (a * n ** 2 + b * x * y + c * n + d !== 0) return 0;
    return 1 + Number(2 * a * n + b * x + c === 0 && 2 * a * n + b * y + c === 0);
  }];
}

const H = centered(0);
const H1 = centered(1);
const H2 = centered(2);
const D = line(-1, 1, 0);
const S = conic(1, 2, -9, 14);
const T = conic(3, -2, -15, 18);
const L = line(1, 2, -4);
const R = line(2, 1, -4);

const products = [
  { factors: [[H, 1], [D, 1], [H1, 1]], rows: [3, 2, 1, 1, 1],
    target: [2, 1, 2], caps: [450, 465] },
  { factors: [[H, 4], [H2, 2], [S, 3], [T, 1]], rows: [8, 4, 0, 5, 4],
    target: [2, 0, 10], caps: [860, 860] },
  { factors: [[H, 3], [D, 1], [H1, 1]], rows: [7, 4, 3, 1, 1],
    target: [3, 0, 2], caps: [850, 865] },
  { factors: [[L, 6], [R, 6], [H2, 3], [H1, 5], [S, 1]], rows: [0, 5, 10, 0, 6],
    target: [3, 1, 15], caps: [800, 820] },
  { factors: [[H, 3], [H1, 2], [H2, 1]], rows: [6, 5, 4, 3, 2],
    target: [4, 0, 1], caps: [400, 520] },
  { factors: [[H1, 2], [S, 1], [T, 3]], rows: [0, 2, 4, 3, 0],
    target: [4, 1, 6], caps: [700, 720] },
  { factors: [[H, 5], [D, 1], [H2, 2], [H1, 3]], rows: [11, 8, 7, 5, 3],
    target: [4, 1, 2], complement: true, caps: [850, 925] },
  { factors: [[H, 1], [D, 2], [H2, 1]], rows: [4, 1, 2, 1, 0],
    target: [4, 2, 4], caps: [550, 535] },
  { factors: [[H, 3], [H1, 2], [S, 1]], rows: [6, 5, 4, 3, 0],
    target: [4, 2, 3], complement: true, caps: [800, 840] },
  { factors: [[H, 3], [D, 3], [H1, 1], [S, 2]], rows: [9, 4, 5, 3, 3],
    dLower: [500, 510] },
];

function checkProducts() {
  for (const product of products) {
    const { factors, rows, target, complement, caps, dLower } = product;
    const degree = factors.reduce((sum, [[d], e]) => sum + d * e, 0);
    for (let t = 0; t <= 4; t++) {
      for (let x = 0; x <= t; x++) {
        const group = Math.min(x, t - x);
        const inTarget = target && t === target[0] && (complement ? group !== target[1] : group === target[1]);
        const required = rows[t] + (inTarget ? target[2] : 0);
        const actual = factors.reduce((sum, [[, order], e]) => sum + e * order(x, t - x), 0);
        assert.ok(actual >= required);
      }
    }
    if (caps) {
      assert.deepEqual(profiles.map((profile) => 10 * (100 * degree - dot(profile, rows)) / target[2]), caps);
    } else {
      assert.deepEqual(profiles.map((profile) => 10 * (dot(profile, rows) - 100 * (degree - 3)) / 3), dLower);
    }
  }
  assert.deepEqual(profiles.map((profile) => dot(profile, products[4].rows)), [1160, 1148]);
  const tailConstant = 24n ** 3n * 2n ** 5n * 120n ** 242n;
  assert.equal(144 * 99 + 112 * 399 - 58_000, 944);
  assert.equal(189 * 129 + 112 * 339 - 58_000, 4349);
  assert.ok(tailConstant ** 125n < 10n ** (550n * 118n));
  assert.ok(tailConstant ** 1000n < 10n ** (120n * 4349n));
  console.log("Ten products: exact label orders, group bounds and column-gap exponents checked");
}

function checkCover() {
  const weights = [
    [110], [205, 205], [361, 278, 361], [229, 271, 271, 229], [85, 236, 358, 236, 85],
  ];
  const cover = [
    [[1, 0, 0], 131], [[0, 1, 0], 131],
    [[1, 0, -1], 74], [[0, 1, -1], 74],
    [[1, 0, -2], 98], [[0, 1, -2], 98],
    [[1, 1, -2], 132], [[1, 1, -3], 99], [[1, 1, -4], 162],
  ];
  const points = weights.flatMap((row, t) => row.map((w, x) => ({ coordinates: [x, t - x, 1], w })));
  const rowTotals = weights.map((row) => row.reduce((sum, w) => sum + w, 0));
  assert.deepEqual(rowTotals, [110, 410, 1000, 1000, 1000]);
  assert.equal(cover.reduce((sum, [, w]) => sum + w, 0), 999);
  assert.equal(points.reduce((sum, { w }) => sum + w ** 2, 0), 939846);
  for (const { coordinates, w } of points) {
    const assigned = cover.reduce((sum, [a, amount]) => sum + (dot(a, coordinates) === 0 ? amount : 0), 0);
    assert.ok(w > 0 && w <= assigned);
  }
  for (const [a] of cover) {
    const incidence = points.reduce((sum, { coordinates, w }) => sum + (dot(a, coordinates) === 0 ? w : 0), 0);
    assert.ok(incidence <= (a[0] === a[1] ? 1000 : 990));
  }
  console.log("Quintic all-degree obstruction: 15 weights and nine covering lines checked");
}

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function roughComponents(value) {
  const factors = [];
  let inactiveFive = false;
  for (let p = 2; p * p <= value; p++) {
    let power = 1;
    while (value % p === 0) {
      power *= p;
      value /= p;
    }
    if (p === 5 && power === 5) inactiveFive = true;
    if (p >= 5 && power > 1 && power !== 5) factors.push(power);
  }
  if (value === 5) inactiveFive = true;
  if (value >= 7) factors.push(value);
  return { factors, inactiveFive };
}

function checkLabels() {
  let count = 0;
  let activeFive = 0;
  let inactiveFive = 0;
  const passCounts = [0, 0, 0, 0, 0];
  for (const residue of [9, 64]) {
    for (let n = residue; n <= 3000; n += 72) {
      if (n < 12) continue;
      const rows = Array.from({ length: 5 }, (_, t) => roughComponents(n - t));
      const [q0, q1, q2, q3, q4] = rows.map(({ factors }) => factors.reduce((a, b) => a * BigInt(b), 1n));
      const upper = Math.floor(n / 2);
      for (let j = 6; j <= upper; j++) {
        const h = BigInt(j) * BigInt(n - j);
        const h1 = h - BigInt(n - 1);
        const h2 = h - BigInt(2 * (n - 2));
        const mid2 = gcd(q2, h1);
        const end3 = gcd(q3, h);
        const end4 = gcd(q4, h);
        const next4 = gcd(q4 / end4, h1);
        const mid4 = q4 / end4 / next4;
        const direct = rows.map(({ factors }, t) => factors.every((p) => j % p <= t));
        assert.deepEqual(direct, [
          h % q0 ** 2n === 0n,
          h % q1 === 0n,
          h % (q2 / mid2) === 0n && h1 % mid2 ** 2n === 0n,
          h1 % (q3 / end3) === 0n,
          h2 % mid4 ** 2n === 0n,
        ]);
        direct.forEach((value, t) => { passCounts[t] += Number(value); });
        count++;
      }
      if (rows.some(({ factors }) => factors.some((p) => p % 5 === 0))) activeFive++;
      if (rows.some(({ inactiveFive: flag }) => flag)) inactiveFive++;
    }
  }
  assert.ok(passCounts.every((value) => value > 0));
  assert.ok(activeFive > 0 && inactiveFive > 0);
  assert.deepEqual(roughComponents(80), { factors: [], inactiveFive: true });
  assert.ok(7 % 5 > 1);
  const n = 2529;
  const j = 627;
  assert.deepEqual(roughComponents(n - 4), { factors: [25, 101], inactiveFive: false });
  assert.equal(j % 25, 2);
  assert.equal((n - 4) / 25 % 25, 1);
  assert.equal((j - 2) / 25, 25);
  assert.equal((n - 4) / 25, 101);
  for (let a = 25, b = 101; a > 0; a = Math.floor(a / 5), b = Math.floor(b / 5)) {
    assert.ok(a % 5 <= b % 5);
  }
  assert.equal((j - 2) * (n - j - 2) % (5 ** 6), 0);
  assert.notEqual((j - 2) * (n - j - 2) % (5 ** 7), 0);
  console.log(`Direct low-label comparison: ${count} pairs, ${activeFive} active-five and ${inactiveFive} inactive-five rows`);
}

checkProducts();
checkCover();
checkLabels();
