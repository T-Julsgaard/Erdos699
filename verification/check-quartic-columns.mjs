import assert from "node:assert/strict";

const classes = [
  { residue: 48, c1: 1, c2: 2, cutoff: 15n },
  { residue: 27, c1: 2, c2: 1, cutoff: 7n },
];

function roughPart(value) {
  while (value % 2 === 0) value /= 2;
  while (value % 3 === 0) value /= 3;
  return value;
}

function components(rough) {
  const result = [];
  for (let p = 5; p * p <= rough; p += 2) {
    if (rough % p !== 0) continue;
    let power = 1;
    do {
      rough /= p;
      power *= p;
    } while (rough % p === 0);
    result.push({ p, power });
  }
  if (rough > 1) result.push({ p: rough, power: rough });
  return result;
}

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function inverse(a, modulus) {
  let r = modulus;
  let s = 0;
  let next = 1;
  while (a !== 0) {
    const quotient = Math.floor(r / a);
    [r, a] = [a, r % a];
    [s, next] = [next, s - quotient * next];
  }
  assert.equal(r, 1);
  return (s + modulus) % modulus;
}

function* rowOneColumns(n, q1, row) {
  let residues = [0];
  for (const { power } of row) {
    const cofactor = q1 / power;
    const idempotent = cofactor * inverse(cofactor % power, power);
    residues = residues.concat(residues.map((r) => (r + idempotent) % q1));
  }
  for (const residue of residues) {
    for (let j = residue; j <= Math.floor(n / 2); j += q1) {
      if (j > 4) yield j;
    }
  }
}

function lowPasses(j, row, t) {
  return row.every(({ power }) => j % power <= t);
}

function digitsPass(n, j, p) {
  while (j > 0) {
    if (j % p > n % p) return false;
    [n, j] = [Math.floor(n / p), Math.floor(j / p)];
  }
  return true;
}

function quotientPasses(n, j, row, t) {
  return row.every(({ p, power }) => digitsPass((n - t) / power, Math.floor(j / power), p));
}

function squareSplitPasses(n, j, rough, c1) {
  const [q0, q1, q2, q3] = rough.map(BigInt);
  const h = BigInt(j) * BigInt(n - j);
  if (h % q1 !== 0n) return false;
  const a = h / q1;
  const shifted = a - BigInt(c1);
  const middle = gcd(q2, shifted);
  const ends = gcd(q3, a);
  return a % (q0 ** 2n * (q2 / middle) * ends) === 0n
    && shifted % (middle ** 2n * (q3 / ends)) === 0n;
}

function cofactorBound(n, u, v, c1, c2) {
  const row = BigInt(n);
  return 64n * (row - 1n) ** 3n * BigInt(u) ** 4n * BigInt(v)
    <= BigInt(c1 ** 3 * c2 ** 2) * row ** 4n;
}

function checkSmallRows() {
  let pairs = 0;
  const rowPasses = [0, 0, 0, 0];
  for (const { residue, c1, c2 } of classes) {
    for (let n = residue; n <= 10_000; n += 72) {
      const rough = [0, 1, 2, 3].map((t) => roughPart(n - t));
      const [q0, q1, q2, q3] = rough.map(BigInt);
      const rows = rough.map(components);
      const crt = [...rowOneColumns(n, rough[1], rows[1])].sort((a, b) => a - b);
      const direct = [];
      for (let j = 5; j <= Math.floor(n / 2); j++) {
        const byLabels = rows.map((row, t) => lowPasses(j, row, t));
        const h = BigInt(j) * BigInt(n - j);
        const h1 = h - BigInt(n - 1);
        const conic = BigInt(n - 1) * BigInt(n - 2) - h;
        const middle = gcd(q2, h1);
        const ends = gcd(q3, h);
        const byProducts = [
          h % (q0 ** 2n) === 0n,
          h % q1 === 0n,
          h % (q2 / middle) === 0n && h1 % (middle ** 2n) === 0n,
          h1 % (q3 / ends) === 0n,
        ];
        assert.deepEqual(byProducts, byLabels);
        if (byLabels[1]) assert.equal(conic % q1, 0n);
        if (byLabels[2]) assert.equal(conic % (q2 / middle), 0n);
        if (byLabels[3]) assert.equal(conic % (q3 / ends), 0n);
        for (let t = 0; t <= 3; t++) rowPasses[t] += Number(byLabels[t]);
        const low = byLabels.every(Boolean);
        assert.equal(squareSplitPasses(n, j, rough, c1), low);
        if (byLabels[1]) direct.push(j);
        if (low) assert.ok(cofactorBound(n, rough[0], rough[3], c1, c2));
        pairs++;
      }
      assert.deepEqual(crt, direct);
    }
  }
  assert.ok(rowPasses.every((count) => count > 0));
  console.log(`Direct low-label and CRT checks: ${pairs} pairs through n=10000`);
}

function scanRows(limit, { residue, c1, c2, cutoff }) {
  const counts = { rows: 0, cofactor: 0, rowOne: 0, rowsOneZero: 0,
    quotientOneZero: 0, rowsOneZeroTwo: 0, allLow: 0, allDigits: 0 };
  const samples = {};
  for (let n = residue; n <= limit; n += 72) {
    counts.rows++;
    const u = roughPart(n);
    const v = roughPart(n - 3);
    const passes = cofactorBound(n, u, v, c1, c2);
    if (!passes) continue;
    assert.ok(cutoff * BigInt(u) ** 4n * BigInt(v) < BigInt(n));
    counts.cofactor++;
    samples.cofactor ??= { n, u, v };
    const rough = [u, (n - 1) / c1, (n - 2) / c2, v];
    const rows = rough.map(components);
    for (const j of rowOneColumns(n, rough[1], rows[1])) {
      counts.rowOne++;
      if (j % u !== 0) continue;
      counts.rowsOneZero++;
      samples.rowsOneZero ??= { n, j, u, v };
      if (quotientPasses(n, j, rows[0], 0) && quotientPasses(n, j, rows[1], 1)) {
        counts.quotientOneZero++;
        samples.quotientOneZero ??= { n, j, u, v };
      } else {
        samples.firstQuotientRejection ??= { n, j, u, v };
      }
      if (!lowPasses(j, rows[2], 2)) continue;
      counts.rowsOneZeroTwo++;
      samples.rowsOneZeroTwo ??= { n, j, u, v };
      if (!lowPasses(j, rows[3], 3)) continue;
      counts.allLow++;
      samples.allLow ??= { n, j, u, v };
      const full = rows.every((row, t) => quotientPasses(n, j, row, t));
      assert.equal(full, rows.every((row) => row.every(({ p }) => digitsPass(n, j, p))));
      if (full) counts.allDigits++;
    }
  }
  console.log(`${residue} mod 72: ${JSON.stringify({ counts, samples })}`);
  assert.equal(counts.allDigits, 0, `Check reported rows in class ${residue}`);
}

const limit = Number(process.argv[2] ?? "10000000");
assert.ok(Number.isInteger(limit) && limit >= 27 && limit <= 100_000_000);
checkSmallRows();
for (const rowClass of classes) scanRows(limit, rowClass);
