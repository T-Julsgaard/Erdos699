import assert from "node:assert/strict";

const constant = 3n ** 14n * 2n ** 10n * 20n ** 5n;

function powerOn(value, p) {
  let power = 1n;
  while (value % p === 0n) {
    power *= p;
    value /= p;
  }
  return power;
}

function checkColumnProduct() {
  const exponents = [5, 4, 3, 2, 1, 0, 0, 0, 0];
  const orders = exponents.map((_, t) =>
    Array.from({ length: t + 1 }, (_, x) => exponents[x] + exponents[t - x]));
  assert.equal(2 * exponents.reduce((a, b) => a + b, 0), 30);
  assert.deepEqual(orders.map((row) => Math.min(...row)), [10, 9, 8, 7, 6, 5, 4, 3, 2]);
  assert.deepEqual(orders[6], [5, 4, 4, 4, 4, 4, 5]);
  assert.deepEqual(orders[7], [5, 4, 3, 3, 3, 3, 4, 5]);
  assert.deepEqual(orders[8], [5, 4, 3, 2, 2, 2, 3, 4, 5]);
  assert.equal(120 - 3 * (10 + 9 + 8 + 7), 18);
  assert.equal(120 - 3 * (10 + 9 + 7), 42);
  assert.ok(constant ** 50n < 10n ** 850n);
  console.log("Degree-30 product: nine row orders, label bonuses and carry constants checked");
}

function checkLabeledCover() {
  const weights = [
    [3000], [1500, 1500], [1100, 800, 1100], [300, 1200, 1200, 300],
    [1490, 2000, 3020, 2000, 1490], [1600, 1490, 1910, 1910, 1490, 1600],
    [1000, 1300, 1120, 3160, 1120, 1300, 1000],
    [1, 1700, 1600, 1699, 1699, 1600, 1700, 1],
  ];
  const cover = [
    [1, 0, 0, 800], [0, 1, 0, 800], [1, 0, -1, 700], [0, 1, -1, 700],
    [1, 0, -2, 520], [0, 1, -2, 520], [1, 0, -3, 610], [0, 1, -3, 610],
    [1, 1, -4, 700], [1, 1, -5, 800], [1, 1, -6, 600], [1, 1, -7, 1100],
    [1, -1, 0, 1400],
  ];
  const points = weights.flatMap((row, t) => row.map((w, x) => ({ x, y: t - x, w })));
  const on = ([a, b, c], { x, y }) => a * x + b * y + c === 0;
  assert.deepEqual(weights.map((row) => row.reduce((sum, w) => sum + w, 0)),
    [3000, 3000, 3000, 3000, 10000, 10000, 10000, 10000]);
  assert.equal(cover.reduce((sum, row) => sum + row[3], 0), 9860);
  for (const point of points) {
    const assigned = cover.reduce((sum, line) => sum + (on(line, point) ? line[3] : 0), 0);
    assert.ok(point.w > 0 && point.w <= assigned);
  }
  const incidences = cover.map((line) => points.reduce((sum, p) => sum + (on(line, p) ? p.w : 0), 0));
  assert.deepEqual(incidences,
    [9991, 9991, 9990, 9990, 9950, 9950, 9069, 9069, 10000, 10000, 10000, 10000, 9980]);
  console.log("Strict index-eight label profile: all 36 point weights and 13 lines checked");
}

function smoothResidue(j) {
  return j % 4 >= 2 && [4, 5, 7, 8].includes(j % 9) && j % 5 !== 0 && j % 7 >= 3;
}

function carries(n, j, p) {
  let count = 0;
  for (let power = p; power <= n; power *= p) count += Number(j % power > n % power);
  return count;
}

function checkExactColumn() {
  const modulo = 1260;
  const residue = Array.from({ length: modulo }, (_, n) => n)
    .find((n) => n % 4 === 1 && n % 9 === 3 && n % 5 === 0 && n % 7 === 2);
  const good = Array.from({ length: modulo }, (_, j) => j).filter(smoothResidue);
  assert.equal(good.length, 128);
  assert.ok(good.every((j) => smoothResidue((residue - j + modulo) % modulo)));
  const n = 399140625;
  const j = 3406;
  const positions = [1, 3, 0, 2];
  const primes = [2, 3, 5, 7];
  const powers = primes.map((p, i) => Number(powerOn(BigInt(n - positions[i]), BigInt(p))));
  assert.deepEqual(powers, [16, 2187, 78125, 49]);
  assert.ok(smoothResidue(j) && 8 < j && 2 * j <= n);
  const roughPart = n / (3 * powers[2]);
  assert.equal(roughPart, 1703);
  assert.equal(j % roughPart, 0);
  assert.ok(j % powers[3] > 2);
  const valuations = primes.map((p) => carries(n, j, p));
  assert.deepEqual(valuations, [8, 8, 7, 4]);
  console.log("128 smooth-saturation classes and exact row-zero column (399140625,3406) checked");
}

function powers(base, bound) {
  const result = [];
  for (let value = 1n; value <= bound; value *= base) result.push(value);
  return result;
}

function divideBySmall(value, modulus, p, inverse) {
  return (value + ((p - value % p) * inverse % p) * modulus) / p;
}

function* candidates(minHeight, maxHeight) {
  const twoPowers = powers(2n, maxHeight + 6n);
  const fivePowers = powers(5n, (maxHeight + 7n) / 3n);
  for (let a = 3; a < twoPowers.length; a++) {
    const powerTwo = twoPowers[a];
    const inverseFive = [0n, 1n, 3n, 2n, 4n][Number(powerTwo % 5n)];
    let inverse = divideBySmall(1n, powerTwo, 3n, powerTwo % 3n);
    for (let c = 1; c < fivePowers.length; c++) {
      inverse = divideBySmall(inverse, powerTwo, 5n, inverseFive);
      if (c < 2) continue;
      const powerFive = fivePowers[c];
      const n = 3n * powerFive * inverse;
      const height = n - 7n;
      if (height < minHeight || height > maxHeight) continue;
      if (inverse % 3n === 0n || inverse % 5n === 0n || (n - 1n) % (2n * powerTwo) === 0n) continue;
      yield { n, height, powerTwo, powerFive, roughZero: inverse };
    }
  }
}

function checkSmallCrt() {
  const limit = 100_000n;
  const direct = [];
  for (let n = 25n; n <= limit + 7n; n += 25n) {
    if (n % 8n !== 1n || n % 3n !== 0n || n % 9n === 0n) continue;
    const powerTwo = powerOn(n - 1n, 2n);
    const powerFive = powerOn(n, 5n);
    const roughZero = n / (3n * powerFive);
    if (roughZero < powerTwo) direct.push(n);
  }
  const generated = [...candidates(11n, limit)].map(({ n }) => n).sort((a, b) => Number(a - b));
  assert.ok(direct.length > 0);
  assert.deepEqual(generated, direct);
  console.log(`Direct two-power reconstruction: ${direct.length} exact controls through h=100000`);
}

function smallestLargePower(prime, height) {
  const target = height ** 17n;
  let power = prime;
  while (power ** 25n < target) power *= prime;
  return power;
}

function scan(lowDigits, highDigits) {
  const minHeight = 10n ** BigInt(lowDigits);
  const maxHeight = 10n ** BigInt(highDigits);
  const minThree = smallestLargePower(3n, minHeight);
  const minSeven = smallestLargePower(7n, minHeight);
  const pairs = (powers(2n, maxHeight + 6n).length - 3) *
    (powers(5n, (maxHeight + 7n) / 3n).length - 2);
  let exactTwoFive = 0;
  let passesThree = 0;
  let passesThreeSeven = 0;
  let fullBox = 0;
  for (const { n, height, powerTwo, powerFive, roughZero } of candidates(minHeight, maxHeight)) {
    exactTwoFive++;
    if ((n - 3n) % minThree !== 0n) continue;
    passesThree++;
    if ((n - 2n) % minSeven !== 0n) continue;
    passesThreeSeven++;
    const cofactors = [(n - 1n) / powerTwo, (n - 3n) / powerOn(n - 3n, 3n),
      3n * roughZero, (n - 2n) / powerOn(n - 2n, 7n)];
    const min = height ** 7n;
    const max = height ** 8n;
    if (!cofactors.every((value) => value ** 25n >= min && value ** 25n <= max)) continue;
    assert.equal((3n * powerFive * roughZero) % powerTwo, 1n);
    assert.equal(n % 88200n, 35625n);
    fullBox++;
  }
  console.log(`10^${lowDigits} <= h <= 10^${highDigits}: ${JSON.stringify({
    pairs, exactTwoFive, passesThree, passesThreeSeven, fullBox,
  })}`);
}

const highDigits = Number(process.argv[2] ?? "1000");
const lowDigits = Number(process.argv[3] ?? "7");
assert.ok(Number.isInteger(highDigits) && Number.isInteger(lowDigits));
assert.ok(7 <= lowDigits && lowDigits <= highDigits && highDigits <= 10000);
checkColumnProduct();
checkLabeledCover();
checkExactColumn();
checkSmallCrt();
scan(lowDigits, highDigits);
