import assert from "node:assert/strict";

function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function valuation(value, prime) {
  let exponent = 0;
  for (const p = BigInt(prime); value % p === 0n; value /= p) exponent++;
  return exponent;
}

function components(value) {
  const result = [];
  for (let p = 2; p * p <= value; p++) {
    let power = 1;
    while (value % p === 0) {
      power *= p;
      value /= p;
    }
    if (power > 1) result.push([p, power]);
  }
  if (value > 1) result.push([value, value]);
  return result;
}

function binomialTable(limit) {
  const rows = [[1n]];
  for (let n = 1; n <= limit; n++) {
    const previous = rows[n - 1];
    rows.push(Array.from({ length: n + 1 },
      (_, j) => (previous[j] ?? 0n) + (previous[j - 1] ?? 0n)));
  }
  return rows;
}

function leadingContent(choose, n, i, j) {
  let content = 0n;
  for (let h = 0; h <= i; h++) {
    content = gcd(content, choose(j, i - h) * choose(n - j, h));
  }
  return content;
}

function quartic(choose, n, j, content) {
  const q = choose(n, 4) / content;
  const [a, b, c, d, e] = Array.from({ length: 5 }, (_, r) => {
    const magnitude = choose(j, r) * choose(n - r, 4 - r);
    assert.equal(magnitude % content, 0n);
    return (r % 2 === 0 ? magnitude : -magnitude) / content;
  });
  assert.equal(a, q);
  const I = c ** 2n - 3n * b * d + 12n * a * e;
  const J = 72n * a * c * e + 9n * b * c * d - 27n * a * d ** 2n -
    27n * b ** 2n * e - 2n * c ** 3n;
  const K = J ** 2n - 2n * I ** 3n;
  return { q, I, J, K };
}

function checkQuartic(choose, n, j, content) {
  const { q, I, J, K } = quartic(choose, n, j, content);
  const N = BigInt(n);
  const H = BigInt(j) * BigInt(n - j);
  const H1 = H - (N - 1n);
  const G = (N - 1n) * (N - 2n) - H;
  assert.equal(I * N ** 2n * (N - 1n) ** 2n * (N - 2n) * (N - 3n),
    72n * q ** 2n * H * H1);
  assert.equal(-J * N ** 3n * (N - 1n) ** 3n * (N - 2n) ** 2n * (N - 3n),
    864n * q ** 3n * H ** 2n * H1);
  assert.equal(K * N ** 6n * (N - 1n) ** 6n * (N - 2n) ** 4n * (N - 3n) ** 3n,
    746496n * q ** 6n * H ** 3n * H1 ** 2n * G);
  assert.ok(K > 0n && J < 0n);
  if (n >= 40) assert.ok(K * N ** 7n < 729n * q ** 6n);
  if (n >= 60) assert.ok(-J * N ** 3n < 15n * q ** 3n);
  if (n % 72 === 48) {
    const sigma = valuation(q, 3);
    assert.equal(J % (3n ** BigInt(2 * sigma + 1)), 0n);
    assert.equal(K % (3n ** BigInt(3 * sigma + 3)), 0n);
  } else if (n % 72 === 27) {
    const tau = valuation(q, 2);
    assert.equal(J % (27n * 2n ** BigInt(2 * tau + 4)), 0n);
    assert.equal(K % (27n * 2n ** BigInt(3 * tau + 7)), 0n);
  }
}

function mul(a, b) {
  const out = Array(a.length + b.length - 1).fill(0n);
  for (const [i, x] of a.entries()) {
    for (const [j, y] of b.entries()) out[i + j] += x * y;
  }
  return out;
}

function polynomialPower(p, exponent) {
  let acc = [1n];
  for (let k = 0; k < exponent; k++) acc = mul(acc, p);
  return acc;
}

function checkEnvelopes() {
  const x = [40n, 1n];
  const top = mul(polynomialPower([37n, 1n], 3), polynomialPower([39n, 1n], 6))
    .map((c) => 4n * c);
  const bottom = mul(polynomialPower(x, 7), [4328n, 228n, 3n]);
  assert.equal(top.length, bottom.length);
  assert.ok(top.every((c, r) => c > bottom[r]));
  assert.ok(27n * 60n ** 4n < 30n * 57n * 59n ** 3n);
}

const binomials = binomialTable(240);
function choose(n, j) {
  if (n < binomials.length) return binomials[n][j];
  let value = 1n;
  for (let r = 1; r <= Math.min(j, n - j); r++) {
    value = value * BigInt(n - r + 1) / BigInt(r);
  }
  return value;
}

let valuationChecks = 0;
let endpointChecks = 0;
let inactiveEndpointChecks = 0;
let quarticChecks = 0;
for (let n = 6; n <= 240; n++) {
  for (let i = 2; i <= 10 && 2 * i < n; i++) {
    const local = Array.from({ length: i }, (_, t) => components(n - t)
      .filter(([p]) => p >= i).map(([p, power]) => ({ p, power, t }))).flat();
    for (let j = i + 1; 2 * j <= n; j++) {
      const content = leadingContent(choose, n, i, j);
      const q = choose(n, i) / content;
      for (const { p, power, t } of local) {
        let expected = 0;
        for (let level = p; level <= power; level *= p) expected += Number(j % level > t);
        if (p === i && j % p > t) expected--;
        assert.equal(valuation(q, p), expected, `n=${n} i=${i} j=${j} p=${p}`);
        valuationChecks++;
        if (p === i && power > p) endpointChecks++;
        if (p === i && power === p) inactiveEndpointChecks++;
      }
      if (i === 4) {
        checkQuartic(choose, n, j, content);
        quarticChecks++;
      }
    }
  }
}

checkEnvelopes();
const qOf = (n, i, j) => choose(n, i) / leadingContent(choose, n, i, j);
assert.equal(valuation(qOf(32, 4, 10), 5), 0);
assert.equal(valuation(choose(32, 10), 5), 1);
assert.equal(valuation(qOf(26, 5, 6), 5), 1);
assert.equal(valuation(qOf(25, 5, 6), 5), 1);
assert.equal(valuation(qOf(16, 5, 7), 5), 0);

for (const { n, j, t, f } of [{ n: 480, j: 25, t: 0, f: 1 }, { n: 1632, j: 126, t: 2, f: 2 }]) {
  const p = 5;
  const e = valuation(BigInt(n - t), p);
  const power = p ** e;
  assert.equal(j % power, t / 2);
  assert.equal(valuation(BigInt((n - t) / power - 1), p), f);
  assert.equal(valuation(choose(n, j), p), 0);
  const H = BigInt(j - t / 2) * BigInt(n - j - t / 2);
  assert.equal(valuation(H, p), 2 * e + f);
  const { J, K } = quartic(choose, n, j, leadingContent(choose, n, 4, j));
  assert.ok(valuation(J, p) >= (t === 0 ? e + 2 * f : f));
  assert.ok(valuation(K, p) >= (t === 0 ? 3 * f : 2 * f));
}

console.log(`${valuationChecks} canonical lower-block valuations through n=240, i<=10`);
console.log(`${endpointChecks} active and ${inactiveEndpointChecks} inactive p=i checks`);
console.log(`${quarticChecks} quartic invariants, smooth factors, envelopes and two quotient controls`);
