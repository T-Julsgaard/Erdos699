import assert from "node:assert/strict";

function choose(n, k) {
  let value = 1n;
  for (let r = 1; r <= k; r++) {
    value = (value * BigInt(n - r + 1)) / BigInt(r);
  }
  return value;
}

function gcd(a, b) {
  while (b !== 0n) {
    [a, b] = [b, a % b];
  }
  return a;
}

function smallPrimes(limit) {
  const composite = new Uint8Array(limit + 1);
  const primes = [];
  for (let p = 2; p <= limit; p++) {
    if (composite[p]) continue;
    primes.push(p);
    for (let multiple = p * p; multiple <= limit; multiple += p) {
      composite[multiple] = 1;
    }
  }
  return primes;
}

function carryCount(n, k, p) {
  let count = 0;
  for (let power = p; power <= n; power *= p) {
    count += Number(n % power < k % power);
  }
  return count;
}

function lucasDivides(n, k, p) {
  while (k > 0) {
    if (k % p > n % p) return true;
    k = Math.floor(k / p);
    n = Math.floor(n / p);
  }
  return false;
}

function checkBinomials() {
  const limit = 200;
  const primes = smallPrimes(limit);
  let triples = 0;
  let discriminantChecks = 0;
  let valuations = 0;

  for (let n = 4; n <= limit; n++) {
    const half = Math.floor(n / 2);
    const rowPrimes = primes.filter((p) => p <= n);
    const row = Array.from({ length: half + 1 }, (_, k) => choose(n, k));
    const primeSupports = row.map((coefficient, k) =>
      rowPrimes.filter((p) => {
        let quotient = coefficient;
        const divisor = BigInt(p);
        let exponent = 0;
        while (quotient % divisor === 0n) {
          quotient /= divisor;
          exponent++;
        }
        assert.equal(carryCount(n, k, p), exponent);
        const byDigits = lucasDivides(n, k, p);
        assert.equal(byDigits, exponent > 0);
        valuations++;
        return byDigits;
      }),
    );

    for (let j = 2; j <= half; j++) {
      const jPrimes = new Set(primeSupports[j]);
      for (let i = 1; i < j; i++) {
        const shared = gcd(row[i], row[j]);
        const byGcd = rowPrimes.find((p) => p >= i && shared % BigInt(p) === 0n);
        const byDigits = primeSupports[i].find((p) => p >= i && jPrimes.has(p));
        assert.equal(byGcd, byDigits);
        assert.ok(byGcd, `Bad triple (${n}, ${i}, ${j})`);
        triples++;

        if (n <= 60 && i >= 2) {
          let content = 0n;
          for (let h = 0; h <= i; h++) {
            content = gcd(content, choose(j, i - h) * choose(n - j, h));
          }
          assert.equal(row[i] % content, 0n);
          const canonical = row[i] / content;
          assert.equal(shared % canonical, 0n);
          assert.ok(
            canonical ** 4n * BigInt(i) ** BigInt(i) >= BigInt(2 * (n - 1)) ** BigInt(i),
          );
          discriminantChecks++;
        }
      }
    }
  }

  const strictThresholdExceptions = [
    [10, 3, 5, 12n],
    [16, 2, 6, 8n],
    [28, 5, 14, 1080n],
    [2048, 2, 713, 1024n],
  ];
  for (const [n, i, j, expected] of strictThresholdExceptions) {
    assert.equal(gcd(choose(n, i), choose(n, j)), expected);
  }
  console.log(`Exact row checks: ${triples} triples, ${valuations} valuation comparisons, ${discriminantChecks} canonical-divisor checks`);
}

function checkPrimeGaps() {
  const limit = 1_000_000_000;
  const segmentSize = 1 << 20;
  const basePrimes = smallPrimes(Math.floor(Math.sqrt(limit))).slice(1);
  let previous = 2;
  let count = 1;
  let maximum = 0;
  let first = 0;
  for (let low = 3; low <= limit; low += 2 * segmentSize) {
    const high = Math.min(low + 2 * (segmentSize - 1), limit);
    const composite = new Uint8Array(Math.floor((high - low) / 2) + 1);
    for (const p of basePrimes) {
      if (p * p > high) break;
      let firstMultiple = Math.max(p * p, Math.ceil(low / p) * p);
      if (firstMultiple % 2 === 0) firstMultiple += p;
      for (let index = (firstMultiple - low) / 2; index < composite.length; index += p) {
        composite[index] = 1;
      }
    }
    for (let index = 0; index < composite.length; index++) {
      if (composite[index]) continue;
      const p = low + 2 * index;
      if (p - previous > maximum) {
        maximum = p - previous;
        first = previous;
      }
      previous = p;
      count++;
    }
  }
  assert.equal(count, 50_847_534);
  assert.equal(maximum, 282);
  assert.equal(first, 436_273_009);
  assert.equal(previous, 999_999_937);
  assert.ok(limit - previous < maximum);
  console.log(`Prime-gap check: ${count} primes, maximum gap ${maximum} first after ${first}, last prime ${previous}`);
}

function checkEnvelope() {
  const start = 10n ** 9n;
  const primes = smallPrimes(1023).map(BigInt);
  const startValues = 1023 - 290 + 1;
  let breakpoints = 0;
  let smallest;

  for (let i = 290n; i <= 1023n; i++) {
    const small = primes.filter((p) => p < i);
    const exponent = 4n * BigInt(small.length);
    assert.ok(i > exponent);
    const iPower = i ** i;
    let end = start;
    for (let doublings = 0; (2n * (end - 1n)) ** i <= iPower * end ** exponent; doublings++) {
      assert.ok(doublings < 17);
      end *= 2n;
    }

    const powers = [];
    let envelope = 1n;
    for (const p of small) {
      let power = p;
      while (power <= start) {
        if (i % power !== 0n) envelope *= p;
        power *= p;
      }
      for (; power < end; power *= p) powers.push({ power, p });
    }
    powers.sort((a, b) => (a.power < b.power ? -1 : 1));
    for (const { power: n, p } of [{ power: start, p: 1n }, ...powers]) {
      envelope *= p;
      const numerator = (2n * (n - 1n)) ** i;
      const denominator = iPower * envelope ** 4n;
      assert.ok(numerator > denominator, `Envelope failed at (${i}, ${n})`);
      const floor = numerator / denominator;
      if (smallest === undefined || floor < smallest.floor) smallest = { i, n, floor };
    }
    breakpoints += powers.length;
  }

  assert.equal(breakpoints, 21_564);
  assert.equal(breakpoints + startValues, 22_298);
  assert.deepEqual(smallest, { i: 294n, n: 283n ** 4n, floor: 53_180n });
  console.log(`Envelope check: ${breakpoints} breakpoints and ${startValues} start values, minimum ratio floor ${smallest.floor} at i=${smallest.i}, n=${smallest.n}`);
}

checkBinomials();
checkPrimeGaps();
checkEnvelope();
