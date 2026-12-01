import assert from "node:assert/strict";

const rowClasses = [
  { residue: 48n, p: 2n, aMin: 3, q: 3n, bMin: 1, factor: 4n, weighted: 60n },
  { residue: 27n, p: 3n, aMin: 1, q: 2n, bMin: 3, factor: 8n, weighted: 14n },
];

function powers(base, bound) {
  const result = [];
  for (let value = 1n; value <= bound; value *= base) result.push(value);
  return result;
}

function fourthRoot(value) {
  let root = 1n << BigInt(Math.ceil(value.toString(2).length / 4));
  for (;;) {
    const next = (3n * root + value / root ** 3n) / 4n;
    if (next >= root) return root;
    root = next;
  }
}

function divideResidueByPrime(residue, modulus, prime, modulusInverse) {
  const correction = ((prime - residue % prime) * modulusInverse) % prime;
  return (residue + correction * modulus) / prime;
}

function retainsRowBound(n, u, v, factor) {
  return 64n * (n - 1n) ** 3n * u ** 4n * v <= factor * n ** 4n;
}

function shortDecimal(value) {
  const digits = value.toString();
  return digits.length <= 24 ? digits : `${digits.slice(0, 12)}… (${digits.length} digits)`;
}

function describe(row) {
  if (!row) return null;
  const { n, u, v, a, b } = row;
  return { a, b, n: shortDecimal(n), u: shortDecimal(u), v: shortDecimal(v) };
}

function scan(limit, { residue, p, aMin, q, bMin, factor, weighted }) {
  const powersP = powers(p, limit / 3n);
  const powersQ = powers(q, (limit - 3n) / 3n);
  let inverseCandidates = 0;
  let exactRows = 0;
  let cofactorBound = 0;
  let productBound = 0;
  let weightedBound = 0;
  let bothNonunit = 0;
  let bothAboveTwentiethPower = 0;
  let largest;
  let largestWithProductBound;
  let largestWithWeightedBound;
  let largestWithBothNonunit;
  let largestWithBothAboveTwentiethPower;
  for (let b = bMin; b < powersQ.length; b++) {
    const modulus = powersQ[b];
    const maxU = fourthRoot(modulus - 1n);
    assert.ok(maxU ** 4n < modulus && (maxU + 1n) ** 4n >= modulus);
    const modulusInverse = modulus % p;
    assert.equal((modulus * modulusInverse) % p, 1n);
    let inverse = 1n;
    for (let a = 1; a < powersP.length; a++) {
      inverse = divideResidueByPrime(inverse, modulus, p, modulusInverse);
      if (a < aMin || inverse > maxU) continue;
      const u = inverse;
      const m = powersP[a] * u;
      const n = 3n * m;
      if (n > limit || n % 72n !== residue) continue;
      inverseCandidates++;
      assert.equal(m % modulus, 1n);
      const v = (m - 1n) / modulus;
      if (v === 0n || u % 2n === 0n || u % 3n === 0n || v % 2n === 0n || v % 3n === 0n) continue;
      exactRows++;
      if (!retainsRowBound(n, u, v, factor)) continue;
      cofactorBound++;
      const row = { n, u, v, a, b };
      if (!largest || n > largest.n) largest = row;
      if ((u * v) ** 6n >= 4096n * n ** 5n) continue;
      productBound++;
      if (!largestWithProductBound || n > largestWithProductBound.n) largestWithProductBound = row;
      if (weighted * (u ** 2n * v) ** 3n >= n ** 2n) continue;
      weightedBound++;
      if (!largestWithWeightedBound || n > largestWithWeightedBound.n) largestWithWeightedBound = row;
      if (u === 1n || v === 1n) continue;
      bothNonunit++;
      if (!largestWithBothNonunit || n > largestWithBothNonunit.n) largestWithBothNonunit = row;
      if (u ** 20n < n || v ** 20n < n) continue;
      bothAboveTwentiethPower++;
      if (!largestWithBothAboveTwentiethPower || n > largestWithBothAboveTwentiethPower.n) {
        largestWithBothAboveTwentiethPower = row;
      }
    }
  }
  return {
    exponentPairs: Math.max(0, powersP.length - aMin) * Math.max(0, powersQ.length - bMin),
    inverseCandidates, exactRows, cofactorBound, productBound, weightedBound, bothNonunit,
    bothAboveTwentiethPower,
    largest: describe(largest),
    largestWithProductBound: describe(largestWithProductBound),
    largestWithWeightedBound: describe(largestWithWeightedBound),
    largestWithBothNonunit: describe(largestWithBothNonunit),
    largestWithBothAboveTwentiethPower: describe(largestWithBothAboveTwentiethPower),
  };
}

const exponent = Number(process.argv[2] ?? "100");
assert.ok(Number.isInteger(exponent) && exponent >= 2 && exponent <= 10_000);
const limit = 10n ** BigInt(exponent);
for (const rowClass of rowClasses) {
  const result = scan(limit, rowClass);
  console.log(`${rowClass.residue} mod 72 through 10^${exponent}: ${JSON.stringify(result)}`);
}
