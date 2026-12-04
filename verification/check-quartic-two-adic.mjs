// Replay for the two-adic quartic note (research/quartic-two-adic.md).
// Usage: node verification/check-quartic-two-adic.mjs [columns]
//   1. Polynomial identities for Q by grid evaluation.
//   2. Random constructed columns in the class 48 mod 72 that satisfy every rough
//      low-label congruence on rows 0..3: exact divisibility of H*Q by
//      2^(6t+2) g_o^3 Q1^3 Q2^2 E, and v_2(Q) = 4t + 2 when 4t + 1 < a.
//   3. The exact Bezout certificate at (mu, nu, tau) = (1/10, 3/10, 3/40), with
//      multiplicities of every support curve computed by Taylor shifts.
import assert from "node:assert/strict";

const COLUMNS = Number(process.argv[2] ?? 2000);

// ---------- 1. identities ----------
const Qf = (n, j) => {
  const H = j * (n - j);
  return 4n * H * H - 2n * n * (n - 1n) * H + n * (n - 1n) ** 2n * (n - 2n);
};
let ids = 0;
for (let n = -12n; n <= 12n; n++) {
  for (let j = -12n; j <= 12n; j++) {
    const H = j * (n - j), D = n - 2n * j;
    assert.equal(Qf(n, j), n * (n - 2n) * ((n - 1n) ** 2n - H) - H * D * D);
    assert.equal(Qf(n, j) - Qf(n, j) + Qf(0n, j), 4n * j ** 4n);
    ids++;
  }
}

// ---------- 2. constructed columns ----------
let seed = 0x699n;
const rand = (m) => { seed = (seed * 6364136223846793005n + 1442695040888963407n) & ((1n << 64n) - 1n); return (seed >> 17n) % m; };
const factorRough = (x) => {           // prime-power components of x supported on p >= 5
  const out = [];
  while (x % 2n === 0n) x /= 2n;
  while (x % 3n === 0n) x /= 3n;
  for (let p = 5n; p * p <= x; p += 2n) {
    if (x % p) continue;
    let q = 1n;
    while (x % p === 0n) { x /= p; q *= p; }
    out.push(q);
  }
  if (x > 1n) out.push(x);
  return out;
};
const egcd = (a, b) => { let [r0, r1, s0, s1] = [a, b, 1n, 0n]; while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; } return [r0, s0]; };
const mod = (a, m) => ((a % m) + m) % m;
const crt = (parts) => parts.reduce(([r, m], [r2, m2]) => {
  const [, inv] = egcd(m % m2, m2);
  const k = mod((r2 - r) * inv, m2);
  return [r + m * k, m * m2];
}, [0n, 1n]);
const v2 = (x) => { let c = 0; x = x < 0n ? -x : x; while (x % 2n === 0n) { x /= 2n; c++; } return c; };
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a < 0n ? -a : a; };

let made = 0, exactOrder = 0;
while (made < COLUMNS) {
  const a = 3 + Number(rand(28n));
  const u = 1n + 2n * rand(30000n);
  if (u % 3n === 0n) continue;
  const n = 3n * (1n << BigInt(a)) * u;
  if (n % 72n !== 48n) continue;
  const comps = [];
  for (const q of factorRough(u)) comps.push([0n, q]);                         // row 0, label 0
  const row = (t, labels) => factorRough(n - t).map((q) => [labels[Number(rand(BigInt(labels.length)))], q, t]);
  const r1 = row(1n, [0n, 1n]), r2 = row(2n, [0n, 1n, 2n]), r3 = row(3n, [0n, 1n, 2n, 3n]);
  let E = 1n;
  for (const [r, q] of r3) if (r === 0n || r === 3n) E *= q;
  const tMax = Math.max(0, Math.floor((a - 2) / 4));
  const t = Number(rand(BigInt(tMax + 1)));
  const parts = [...comps, ...[...r1, ...r2, ...r3].map(([r, q]) => [r, q]), [1n << BigInt(t), 1n << BigInt(t + 1)]];
  const [j0, L] = crt(parts);
  const j = j0 + L * rand(5n);
  const H = j * (n - j), Q = Qf(n, j);
  const g = gcd(n, j);
  let go = g; while (go % 2n === 0n) go /= 2n;
  const Q1 = factorRough(n - 1n).reduce((x, y) => x * y, 1n);
  const Q2 = factorRough(n - 2n).reduce((x, y) => x * y, 1n);
  assert.equal(Q1, n - 1n);
  assert.equal(2n * Q2, n - 2n);
  assert.equal(v2(j), t);
  if (4 * t + 1 < a) { assert.equal(v2(Q), 4 * t + 2); exactOrder++; }
  const divisor = (1n << BigInt(6 * t + 2)) * go ** 3n * Q1 ** 3n * Q2 ** 2n * E;
  assert.equal((H * Q) % divisor, 0n, `n=${n} j=${j}`);
  made++;
}

// ---------- 3. exact certificate ----------
class Fr {
  constructor(p, q = 1n) { if (q < 0n) { p = -p; q = -q; } const d = gcd(p, q) || 1n; this.p = p / d; this.q = q / d; }
  add(o) { return new Fr(this.p * o.q + o.p * this.q, this.q * o.q); }
  mul(o) { return new Fr(this.p * o.p, this.q * o.q); }
  le(o) { return this.p * o.q <= o.p * this.q; }
  ge(o) { return o.le(this); }
}
const F = (p, q = 1) => new Fr(BigInt(p), BigInt(q));
const PTS = [[0, 0], [1, 0], [1, 1], [2, 0], [2, 1], [2, 2], [3, 0], [3, 1], [3, 2], [3, 3]];
// polynomials as maps "a,b" -> coefficient of n^a j^b
const poly = (terms) => new Map(terms.map(([c, a, b]) => [`${a},${b}`, BigInt(c)]));
const binom = (x, k) => { let r = 1n; for (let i = 0n; i < k; i++) r = (r * (x - i)) / (i + 1n); return r; };
const multAt = (P, [p, q]) => {
  // order of the Taylor expansion at (p, q)
  const shifted = new Map();
  for (const [key, c] of P) {
    const [a, b] = key.split(",").map(BigInt);
    for (let al = 0n; al <= a; al++) for (let be = 0n; be <= b; be++) {
      const k = `${al},${be}`;
      shifted.set(k, (shifted.get(k) ?? 0n) + c * binom(a, al) * binom(b, be) * BigInt(p) ** (a - al) * BigInt(q) ** (b - be));
    }
  }
  let m = Infinity;
  for (const [k, c] of shifted) if (c !== 0n) m = Math.min(m, k.split(",").map(Number).reduce((x, y) => x + y));
  return m;
};
const support = [
  // [name, degree, polynomial, lambda]
  ["n", 1, poly([[1, 1, 0]]), F(3, 40)],
  ["j", 1, poly([[1, 0, 1]]), F(1, 20)],
  ["n-j", 1, poly([[1, 1, 0], [-1, 0, 1]]), F(1, 20)],
  ["j-1", 1, poly([[1, 0, 1], [-1, 0, 0]]), F(3, 40)],
  ["n-j-1", 1, poly([[1, 1, 0], [-1, 0, 1], [-1, 0, 0]]), F(3, 40)],
  ["n-1", 1, poly([[1, 1, 0], [-1, 0, 0]]), F(3, 10)],
  ["n-2", 1, poly([[1, 1, 0], [-2, 0, 0]]), F(1, 5)],
  ["G", 2, poly([[1, 0, 2], [-1, 1, 1], [1, 2, 0], [-3, 1, 0], [2, 0, 0]]), F(3, 40)],
];
const mu = F(1, 10), tau = F(3, 40), alpha2 = F(9, 10);
// x: O, A0, A1, B0, B1, B2, C0, C1, C2, C3 with row sums 1, 1, nu = 3/10
const x = [mu, F(1, 2), F(1, 2), F(13, 40), F(7, 20), F(13, 40), F(0), F(3, 20), F(3, 20), F(0)];
assert.ok(x[1].add(x[2]).p === 1n && x[1].add(x[2]).q === 1n);
assert.ok(x[3].add(x[4]).add(x[5]).p === 1n);
assert.equal(`${x[6].add(x[7]).add(x[8]).add(x[9]).p}/${x[6].add(x[7]).add(x[8]).add(x[9]).q}`, "3/10");
let cost = F(0);
const cover = PTS.map(() => F(0));
for (const [name, d, P, lam] of support) {
  const m = PTS.map((pt) => multAt(P, pt));
  cost = cost.add(lam.mul(F(d)));
  // the line n covers only the two-adic weight; every other curve covers points
  if (name !== "n") m.forEach((mi, i) => { cover[i] = cover[i].add(lam.mul(F(mi))); });
  // each support curve satisfies its own inequality (two-adic order tau*ord_J P(0,J) or alpha2 for n)
  let val = F(0);
  m.forEach((mi, i) => { val = val.add(x[i].mul(F(mi))); });
  if (name === "n") val = mu.add(alpha2);
  else if (m[0] > 0) val = val.add(tau.mul(F(1)));    // ord_J P(0,J) = 1 for j and n-j
  assert.ok(val.le(F(d)), `${name} exceeds its degree`);
}
assert.ok(support[0][3].ge(tau), "line n must carry the two-adic weight");
cover.forEach((c, i) => assert.ok(c.ge(x[i]), `point ${PTS[i]} not covered`));
assert.ok(cost.le(F(1)), "certificate cost exceeds one");

console.log(`Identities: ${ids} grid points`);
console.log(`Constructed class-48 columns: ${made}, exact order 4t+2 checked on ${exactOrder}`);
console.log(`Certificate at (1/10, 3/10, 3/40): cost ${cost.p}/${cost.q}, all ten points covered, ${support.length} support curves within degree`);
