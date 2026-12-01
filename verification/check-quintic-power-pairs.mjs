import assert from "node:assert/strict";

const rowClasses = [
  { residue: 9n, p: 3n, first: 2, q: 2n, second: 3,
    lower: [2, 25], upper: [3, 25], nextLower: [19, 50], nextUpper: [21, 50] },
  { residue: 64n, p: 2n, first: 3, q: 3n, second: 2,
    lower: [11, 100], upper: [3, 20], nextLower: [8, 25], nextUpper: [9, 25] },
];

function powers(base, limit) {
  const result = [];
  for (let power = 1n; power <= limit; power *= base) result.push(power);
  return result;
}

function floorRoot(value, degree) {
  const exponent = BigInt(degree);
  let root = 1n << BigInt(Math.ceil(value.toString(2).length / degree));
  for (;;) {
    const next = ((exponent - 1n) * root + value / root ** (exponent - 1n)) / exponent;
    if (next >= root) {
      assert.ok(root ** exponent <= value && (root + 1n) ** exponent > value);
      return root;
    }
    root = next;
  }
}

function cofactorBounds(power, [lo, loDen], [hi, hiDen]) {
  const goal = power ** BigInt(lo);
  const loDegree = loDen - lo;
  const lower = floorRoot(goal, loDegree);
  return {
    min: lower ** BigInt(loDegree) === goal ? lower : lower + 1n,
    max: floorRoot(power ** BigInt(hi), hiDen - hi),
  };
}

function atLeast(cofactor, n, [numerator, denominator]) {
  return cofactor ** BigInt(denominator) >= n ** BigInt(numerator);
}

function atMost(cofactor, n, [numerator, denominator]) {
  return cofactor ** BigInt(denominator) <= n ** BigInt(numerator);
}

function* candidates(limit, { residue, p, q, first, second, lower, upper }) {
  const pPowers = powers(p, limit);
  const qPowers = powers(q, limit - 1n);
  const bounds = pPowers.map((power) => cofactorBounds(power, lower, upper));
  for (let b = second; b < qPowers.length; b++) {
    const modulus = qPowers[b];
    const modulusInverse = modulus % p;
    assert.equal(modulus * modulusInverse % p, 1n);
    let inverse = 1n;
    for (let a = 1; a < pPowers.length; a++) {
      const correction = ((p - inverse % p) * modulusInverse) % p;
      inverse = (inverse + correction * modulus) / p;
      const { min, max } = bounds[a];
      if (a < first || inverse < min || inverse > max) continue;
      const n = pPowers[a] * inverse;
      if (n < 12n || n > limit || n % 72n !== residue || inverse % p === 0n) continue;
      const u1 = (n - 1n) / modulus;
      if (u1 % q === 0n) continue;
      assert.equal(n % modulus, 1n);
      assert.ok(atLeast(inverse, n, lower) && atMost(inverse, n, upper));
      yield { n, a, b, u0: inverse, u1 };
    }
  }
}

function fullPower(value, prime) {
  let power = 1n;
  while (value % prime === 0n) {
    value /= prime;
    power *= prime;
  }
  return power;
}

function acceptsNext(n, u1, { nextLower, nextUpper }) {
  return atLeast(u1, n, nextLower) && atMost(u1, n, nextUpper);
}

function checkSmallRows(rowClass) {
  const limit = 100_000n;
  const direct = [];
  for (let n = rowClass.residue; n <= limit; n += 72n) {
    if (n < 12n) continue;
    const u0 = n / fullPower(n, rowClass.p);
    const u1 = (n - 1n) / fullPower(n - 1n, rowClass.q);
    if (atLeast(u0, n, rowClass.lower) && atMost(u0, n, rowClass.upper) &&
      acceptsNext(n, u1, rowClass)) direct.push(n);
  }
  const generated = [...candidates(limit, rowClass)].filter(({ n, u1 }) => acceptsNext(n, u1, rowClass))
    .map(({ n }) => n).sort((a, b) => Number(a - b));
  assert.deepEqual(generated, direct);
  return direct.length;
}

function scan(limit, rowClass) {
  const pairs = (powers(rowClass.p, limit).length - rowClass.first) *
    (powers(rowClass.q, limit - 1n).length - rowClass.second);
  let firstBox = 0;
  let fullBox = 0;
  let largest;
  for (const { n, a, b, u0, u1 } of candidates(limit, rowClass)) {
    firstBox++;
    if (!acceptsNext(n, u1, rowClass)) continue;
    fullBox++;
    if (!largest || n > largest.n) largest = { n, a, b, u0, u1 };
  }
  const witness = largest && { ...largest, n: String(largest.n), u0: String(largest.u0), u1: String(largest.u1) };
  return { pairs, firstBox, fullBox, largest: witness };
}

const exponent = Number(process.argv[2] ?? "1000");
assert.ok(Number.isInteger(exponent) && exponent >= 2 && exponent <= 10000);
const limit = 10n ** BigInt(exponent);
for (const rowClass of rowClasses) {
  const controls = checkSmallRows(rowClass);
  const wideControls = checkSmallRows({
    ...rowClass, lower: [0, 1], upper: [1, 5], nextLower: [0, 1], nextUpper: [1, 2],
  });
  assert.ok(wideControls > 0);
  const result = scan(limit, rowClass);
  console.log(`${rowClass.residue} mod 72 through 10^${exponent}: ${JSON.stringify({
    controls, wideControls, ...result,
  })}`);
}
