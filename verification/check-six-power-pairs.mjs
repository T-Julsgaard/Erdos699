import assert from "node:assert/strict";

const constant = 41472000n;

function powers(base, bound) {
  const values = [];
  for (let value = 1n; value <= bound; value *= base) values.push(value);
  return values;
}

function atLeastThreePower(height) {
  const target = height ** 3n;
  let power = 9n;
  let exponent = 2;
  while (power ** 5n < target) {
    power *= 3n;
    exponent++;
  }
  return { power, exponent };
}

function inverseFifth(value, modulus, modulusInverse) {
  const correction = ((5n - value % 5n) * modulusInverse) % 5n;
  return (value + correction * modulus) / 5n;
}

function* candidates(minHeight, maxHeight) {
  const powersTwo = powers(2n, maxHeight + 3n);
  const powersFive = powers(5n, (maxHeight + 5n) / 2n);
  for (let a = 3; a < powersTwo.length; a++) {
    const powerTwo = powersTwo[a];
    const modulus = powerTwo / 2n;
    const modulusInverse = [0n, 1n, 3n, 2n, 4n][Number(modulus % 5n)];
    let inverse = 1n;
    for (let c = 1; c < powersFive.length; c++) {
      inverse = inverseFifth(inverse, modulus, modulusInverse);
      if (c < 2) continue;
      const powerFive = powersFive[c];
      const n = 2n * powerFive * inverse;
      const height = n - 5n;
      if (height < minHeight || height > maxHeight) continue;
      if (inverse % 5n === 0n || (n - 2n) % (2n * powerTwo) === 0n) continue;
      yield { a, c, n, height, powerTwo, powerFive, roughZero: inverse };
    }
  }
}

function checkCrtOnSmallRows() {
  const min = 9n;
  const max = 100_000n;
  const generated = [];
  for (const { n } of candidates(min, max)) {
    if ((n - 1n) % 9n === 0n) generated.push(Number(n));
  }
  const direct = [];
  for (let n = 250n; n <= max + 5n; n += 300n) {
    if ((n - 2n) % 8n !== 0n || (n - 1n) % 9n !== 0n) continue;
    let powerTwo = 8n;
    let powerFive = 25n;
    while ((n - 2n) % (2n * powerTwo) === 0n) powerTwo *= 2n;
    while (n % (5n * powerFive) === 0n) powerFive *= 5n;
    const roughZero = n / (2n * powerFive);
    if (roughZero < powerTwo / 2n) direct.push(Number(n));
  }
  assert.ok(direct.length > 0);
  assert.deepEqual(generated.sort((a, b) => a - b), direct);
  console.log(`Direct CRT control: ${direct.length} exact rows through h=100000`);
}

function scan(minPower, maxPower) {
  const minHeight = 10n ** BigInt(minPower);
  const maxHeight = 10n ** BigInt(maxPower);
  assert.ok(constant ** 50n < minHeight ** 59n);
  const { power: minThreePower, exponent: minThreeExponent } = atLeastThreePower(minHeight);
  const nTwo = powers(2n, maxHeight + 3n).length - 3;
  const nFive = powers(5n, (maxHeight + 5n) / 2n).length - 2;
  const counts = { exponentPairs: nTwo * nFive, exactTwoFive: 0, minThreePower: 0,
    threeUpperCap: 0, twoUpperCap: 0, allThreeLowerCaps: 0, jointCap: 0 };
  const rows = [];
  let firstThreePower;
  for (const { a, c, n, height, powerTwo, powerFive, roughZero } of
    candidates(minHeight, maxHeight)) {
    counts.exactTwoFive++;
    if ((n - 1n) % minThreePower !== 0n) continue;
    counts.minThreePower++;
    let u3 = (n - 1n) / minThreePower;
    let b = minThreeExponent;
    while (u3 % 3n === 0n) {
      u3 /= 3n;
      b++;
    }
    firstThreePower ??= { n: String(n), a, b, c, u3: String(u3) };
    const upper = height ** 2n;
    if (u3 ** 5n > upper) continue;
    counts.threeUpperCap++;
    const u2 = (n - 2n) / powerTwo;
    if (u2 ** 5n > upper) continue;
    counts.twoUpperCap++;
    const u5 = 2n * roughZero;
    const lower = height ** 31n;
    if (u2 ** 100n < lower || u5 ** 100n < lower || u3 ** 25n < height ** 9n) continue;
    counts.allThreeLowerCaps++;
    if (u5 ** 8n * u3 ** 7n * u2 ** 6n > constant * height ** 8n) continue;
    counts.jointCap++;
    assert.equal(powerFive * roughZero % (powerTwo / 2n), 1n);
    assert.equal(n % 300n, 250n);
    assert.equal(3n ** BigInt(b) * u3, n - 1n);
    rows.push({ n: String(n), a, b, c, u2: String(u2), u3: String(u3), u5: String(u5) });
  }
  console.log(`10^${minPower} <= h <= 10^${maxPower}: ${JSON.stringify({
    minThreeExponent, counts, firstThreePower, rows,
  })}`);
}

const maxPower = Number(process.argv[2] ?? "1000");
const minPower = Number(process.argv[3] ?? "425");
assert.ok(Number.isInteger(maxPower) && Number.isInteger(minPower));
assert.ok(7 <= minPower && minPower <= maxPower && maxPower <= 10000);
checkCrtOnSmallRows();
scan(minPower, maxPower);
