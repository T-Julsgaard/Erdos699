// Replay for the row-three note (research/quartic-row-three.md), queue item A3.
// Usage: node verification/check-quartic-row-three.mjs [columns]
//   1. The tangent polynomials T (degree 4, interior label) and U (degree 5, endpoint label):
//      their restrictions to n = 3, their expansions at (3, 1) and (3, 0), and their
//      multiplicities at the ten low-label points (exact Taylor shifts). The same for the two
//      products P2 = T(n, j)(j - 1)(2n - 2 - j) and P3 = j U(n, j).
//   2. The three-adic lower bounds read off the expansions, as functions of (s, b).
//   3. The size bounds 7/8 n^4 - 26 n^3 < T < 6 n^4 and 0 < U < 243 n^5 (exhaustively for
//      48 <= n <= 400, on a grid above), and the constants of Propositions 2 and 3.
//   4. Constructed columns in the class 48 mod 72 satisfying every rough low-label congruence
//      on rows 0..3, with a random three-adic residue of j: r3 and s are computed from the
//      definition of L, and the divisibility of Proposition 2 or 3 is checked exactly.
//   5. The sextic R of Proposition 4: identity in H, R(0, j) = 12 j^6, multiplicities, the sign
//      of dR/dH, positivity at H = n^2/4, and on constructed columns the exact divisibility
//      2^(min(6t, a) + 2) g_o Q1^3 Q2^2 I | R with v_2(R) = 6t + 2 when 6t < a.
import assert from "node:assert/strict";

const COLUMNS = Number(process.argv[2] ?? 3000);

// ---------- 1. polynomials as [coefficient, power of n, power of j] ----------
const TT = [
  [4, 0, 4], [-4, 1, 3], [-4, 0, 3], [6, 2, 2], [-14, 1, 2], [12, 0, 2], [-1, 3, 1], [-2, 2, 1],
  [13, 1, 1], [-10, 0, 1], [1, 4, 0], [-6, 3, 0], [13, 2, 0], [-12, 1, 0], [4, 0, 0],
];
const UU = [
  [-4, 0, 5], [12, 1, 4], [46, 2, 3], [-178, 1, 3], [120, 0, 3], [23, 3, 2], [-184, 2, 2], [435, 1, 2],
  [-270, 0, 2], [162, 4, 1], [-1149, 3, 1], [2860, 2, 1], [-2983, 1, 1], [1110, 0, 1], [4, 5, 0],
  [-190, 4, 0], [1202, 3, 0], [-2822, 2, 0], [2778, 1, 0], [-972, 0, 0],
];
const ev = (P, n, j) => P.reduce((s, [c, a, b]) => s + BigInt(c) * n ** BigInt(a) * j ** BigInt(b), 0n);
const mulP = (P, R) => {
  const m = new Map();
  for (const [c, a, b] of P) for (const [d, e, f] of R) {
    const k = `${a + e},${b + f}`;
    m.set(k, (m.get(k) ?? 0) + c * d);
  }
  return [...m].filter(([, c]) => c !== 0).map(([k, c]) => [c, ...k.split(",").map(Number)]);
};
const binom = (x, k) => { let r = 1n; for (let i = 0n; i < k; i++) r = (r * (x - i)) / (i + 1n); return r; };
// Taylor coefficients at (p, q): "al,be" -> coefficient of (n - p)^al (j - q)^be
const shift = (P, p, q) => {
  const out = new Map();
  for (const [c, a, b] of P) {
    for (let al = 0; al <= a; al++) for (let be = 0; be <= b; be++) {
      const k = `${al},${be}`;
      const v = BigInt(c) * binom(BigInt(a), BigInt(al)) * binom(BigInt(b), BigInt(be)) * BigInt(p) ** BigInt(a - al) * BigInt(q) ** BigInt(b - be);
      out.set(k, (out.get(k) ?? 0n) + v);
    }
  }
  for (const [k, v] of [...out]) if (v === 0n) out.delete(k);
  return out;
};
const mult = (P, p, q) => Math.min(...[...shift(P, p, q).keys()].map((k) => k.split(",").map(Number).reduce((x, y) => x + y)));
const PTS = [[0, 0], [1, 0], [1, 1], [2, 0], [2, 1], [2, 2], [3, 0], [3, 1], [3, 2], [3, 3]];
const mults = (P) => PTS.map(([p, q]) => mult(P, p, q));

for (let j = -20n; j <= 20n; j++) {
  assert.equal(ev(TT, 3n, j), 4n * (j - 1n) ** 4n);
  assert.equal(ev(UU, 3n, j), -4n * j ** 4n * (j - 9n));
}
const asObj = (m) => Object.fromEntries([...m].map(([k, v]) => [k, String(v)]).sort());
assert.deepEqual(asObj(shift(TT, 3, 1)), asObj(new Map(Object.entries({
  "0,4": 4n, "1,0": 4n, "1,1": 6n, "1,2": 10n, "1,3": -4n, "2,0": 8n, "2,1": 1n, "2,2": 6n, "3,0": 5n, "3,1": -1n, "4,0": 1n }))));
assert.deepEqual(asObj(shift(UU, 3, 0)), asObj(new Map(Object.entries({
  "0,5": -4n, "0,4": 36n, "1,4": 12n, "1,3": 98n, "1,2": -48n, "1,1": 650n, "1,0": -600n, "2,3": 46n, "2,2": 23n,
  "2,1": 1267n, "2,0": -1184n, "3,2": 23n, "3,1": 795n, "3,0": -718n, "4,1": 162n, "4,0": -130n, "5,0": 4n }))));
assert.deepEqual(mults(TT), [0, 2, 2, 2, 1, 1, 0, 1, 0, 0]);
assert.deepEqual(mults(UU), [0, 2, 3, 1, 2, 2, 1, 0, 0, 0]);
const P2 = mulP(mulP(TT, [[1, 0, 1], [-1, 0, 0]]), [[2, 1, 0], [-1, 0, 1], [-2, 0, 0]]);
const P3 = mulP(UU, [[1, 0, 1]]);
assert.deepEqual(mults(P2), [0, 3, 3, 2, 2, 2, 0, 2, 0, 0]);
assert.deepEqual(mults(P3), [1, 3, 3, 2, 2, 2, 2, 0, 0, 0]);

// ---------- 2. three-adic lower bound from an expansion at (3, r) ----------
const v3 = (x) => { let c = 0; x = x < 0n ? -x : x; if (x === 0n) return Infinity; while (x % 3n === 0n) { x /= 3n; c++; } return c; };
// min over terms c N^al J^be of v3(c) + al (b + 1) + be s, valid when v3(N) = b + 1, v3(J) >= s
const lower3 = (P, r, s, b) => Math.min(...[...shift(P, 3, r)].map(([k, c]) => {
  const [al, be] = k.split(",").map(Number);
  return v3(c) + al * (b + 1) + be * s;
}));
for (let b = 1; b <= 30; b++) for (let s = 1; s <= b; s++) {
  assert.equal(lower3(TT, 1, s, b), Math.min(4 * s, b + 1));
  assert.equal(lower3(UU, 0, s, b), Math.min(4 * s + Math.min(s, 2), b + 2));
}

// ---------- 3. size bounds ----------
let sizeChecks = 0;
const checkSizes = (n, j) => {
  const t = ev(TT, n, j), u = ev(UU, n, j);
  assert.ok(8n * t > 7n * n ** 4n - 208n * n ** 3n && t < 6n * n ** 4n, `T at n=${n}, j=${j}`);
  assert.ok(t > 0n && u > 0n && u < 243n * n ** 5n, `U at n=${n}, j=${j}`);
  sizeChecks++;
};
for (let n = 48n; n <= 400n; n++) for (let j = 0n; j <= n; j++) checkSizes(n, j);
for (const n of [1000n, 12345n, 10n ** 6n, 10n ** 12n, 10n ** 40n]) for (let j = 0n; j <= n; j += n / 500n) checkSizes(n, j);
// Proposition 2: 6 n^4 (n-1)^2 / ((n-1)^3 (n-2)^2 / 4) < 27 n, i.e. 24 n^3 < 27 (n-1)(n-2)^2, at n = 48 (ratio decreasing)
assert.ok(24n * 48n ** 3n < 27n * 47n * 46n ** 2n);
// Proposition 3: 243 n^5 * n / ((n-1)^3 (n-2)^2 / 4) < 1130 n, i.e. 972 n^5 < 1130 (n-1)^3 (n-2)^2, at n = 48
assert.ok(972n * 48n ** 5n < 1130n * 47n ** 3n * 46n ** 2n);
// the second cases: 27 n / (n - 3) < 29 and 1130 n / (3 (n - 3)) < 402 for n >= 48
assert.ok(27n * 48n < 29n * 45n && 1130n * 48n < 402n * 3n * 45n);

// ---------- 4. constructed columns ----------
let seed = 0x699a3n;
const rand = (m) => { seed = (seed * 6364136223846793005n + 1442695040888963407n) & ((1n << 64n) - 1n); return (seed >> 17n) % m; };
const factorRough = (x) => {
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
  const [, inv] = egcd(mod(m, m2), m2);
  return [r + m * mod((r2 - r) * inv, m2), m * m2];
}, [0n, 1n]);

const tally = { interior: 0, endpoint: 0, exactT: 0, exactU: 0 };
let made = 0;
while (made < COLUMNS) {
  const b = 1 + Number(rand(12n));
  const v = 1n + 2n * rand(20000n);
  if (v % 3n === 0n) continue;
  const n = 3n + 3n ** BigInt(b + 1) * v;
  if (n % 72n !== 48n) continue;
  const P3b = 3n ** BigInt(b);
  // three-adic residue of j: random, biased towards high powers at a random label
  const r0 = rand(4n), depth = rand(BigInt(b + 1));
  const res3 = mod(r0 + 3n ** depth * rand(P3b), P3b);
  let u = n / 3n; while (u % 2n === 0n) u /= 2n;
  const comps = factorRough(u).map((q) => [0n, q]);
  const row = (t, labels) => factorRough(n - t).map((q) => [labels[Number(rand(BigInt(labels.length)))], q]);
  const r1 = row(1n, [0n, 1n]), r2 = row(2n, [0n, 1n, 2n]), r3c = row(3n, [0n, 1n, 2n, 3n]);
  const [j0, M] = crt([...comps, ...r1, ...r2, ...r3c, [res3, P3b]]);
  const j = j0 + M * rand(4n);
  const k = n - j;
  // L = max_r gcd(3^b, j - r); check every label attaining it
  const ex = [0n, 1n, 2n, 3n].map((r) => Math.min(b, v3(j - r)));
  const s = Math.max(...ex);
  assert.ok(s >= 1);
  const Q1 = n - 1n, Q2 = (n - 2n) / 2n;
  assert.equal(factorRough(Q1).reduce((x, y) => x * y, 1n), Q1);
  assert.equal(factorRough(Q2).reduce((x, y) => x * y, 1n), Q2);
  for (const r3 of [0n, 1n, 2n, 3n]) {
    if (ex[Number(r3)] !== s) continue;
    let G = 1n;                                   // row-three components at the label r3 of j
    for (const [lab, q] of r3c) if (lab === r3) G *= q;
    if (r3 === 1n || r3 === 2n) {
      const js = r3 === 1n ? j : k;
      assert.ok(Math.min(b, v3(js - 1n)) >= s && mod(js - 1n, G) === 0n);
      const t = ev(TT, n, js);
      const P = t * (js - 1n) * (2n * n - 2n - js);
      const e = s + Math.min(4 * s, b + 1);
      assert.equal(P % (3n ** BigInt(e) * Q1 ** 3n * Q2 ** 2n * G ** 2n), 0n, `P2 n=${n} j=${j}`);
      if (4 * s < b + 1) { assert.equal(v3(t), 4 * s); tally.exactT++; }
      tally.interior++;
    } else {
      const js = r3 === 0n ? j : k;
      assert.ok(Math.min(b, v3(js)) >= s && mod(js, G) === 0n && mod(js, u) === 0n);
      const P = js * ev(UU, n, js);
      const e = s + Math.min(4 * s + Math.min(s, 2), b + 2);
      assert.equal(P % (3n ** BigInt(e) * u * Q1 ** 3n * Q2 ** 2n * G ** 2n), 0n, `P3 n=${n} j=${j}`);
      if (4 * s + Math.min(s, 2) < b + 2 && v3(ev(UU, n, js)) === 4 * s + Math.min(s, 2)) tally.exactU++;
      tally.endpoint++;
    }
  }
  made++;
}

// ---------- 5. the sextic R and Proposition 4 ----------
// R = -12H^3 + 6n(n-1)H^2 - 3n(n-1)^2(n-2)H + n(n-1)^3(n-2)^2, H = j(n - j)
const RH = (n, H) => -12n * H ** 3n + 6n * n * (n - 1n) * H ** 2n - 3n * n * (n - 1n) ** 2n * (n - 2n) * H + n * (n - 1n) ** 3n * (n - 2n) ** 2n;
const RR = [
  [12, 0, 6], [-36, 1, 5], [42, 2, 4], [-6, 1, 4], [-24, 3, 3], [12, 2, 3], [9, 4, 2], [-18, 3, 2], [15, 2, 2], [-6, 1, 2],
  [-3, 5, 1], [12, 4, 1], [-15, 3, 1], [6, 2, 1], [1, 6, 0], [-7, 5, 0], [19, 4, 0], [-25, 3, 0], [16, 2, 0], [-4, 1, 0],
];
for (let n = -9n; n <= 9n; n++) for (let j = -9n; j <= 9n; j++) assert.equal(ev(RR, n, j), RH(n, j * (n - j)));
for (let j = -20n; j <= 20n; j++) assert.equal(ev(RR, 0n, j), 12n * j ** 6n);
assert.deepEqual(mults(RR), [1, 3, 3, 2, 2, 2, 0, 1, 1, 0]);
// Index three (queue Q2): with n weight six and j weight one, the least monomial weight of R is 6,
// so w(R) + 3(3 + 3) + 2(2 + 2 + 2) = 36 = 6 deg R: equality in the monomial barrier (21) of the cubic note.
assert.equal(Math.min(...RR.map(([, a, b]) => 6 * a + b)), 6);
assert.equal(6 + 3 * (3 + 3) + 2 * (2 + 2 + 2), 6 * 6);
// dR/dH = -36H^2 + 12n(n-1)H - 3n(n-1)^2(n-2) has discriminant -288 n (n-3)(n-1)^2 < 0 for n > 3,
// so R decreases in H; on 0 < H <= n^2/4 it lies in [R(n, n^2/4), n(n-1)^3(n-2)^2).
for (let n = 4n; n <= 200n; n++) {
  const disc = (12n * n * (n - 1n)) ** 2n - 4n * 36n * 3n * n * (n - 1n) ** 2n * (n - 2n);
  assert.equal(disc, -288n * n * (n - 3n) * (n - 1n) ** 2n);
}
// 64 R(n, n^2/4) = 28n^6 - 280n^5 + 976n^4 - 1504n^3 + 1024n^2 - 256n: positive coefficients at n = 48 + m
const R64 = [[28n, 6], [-280n, 5], [976n, 4], [-1504n, 3], [1024n, 2], [-256n, 1]];
const shifted = Array(7).fill(0n);
for (const [c, e] of R64) for (let i = 0; i <= e; i++) shifted[i] += c * binom(BigInt(e), BigInt(i)) * 48n ** BigInt(e - i);
assert.ok(shifted.every((c) => c > 0n), "64 R(48 + m, (48 + m)^2 / 4) has a nonpositive coefficient");
for (const n of [48n, 72n, 1000n, 10n ** 9n]) assert.equal(64n * RH(n, n * n / 4n), R64.reduce((s, [c, e]) => s + c * n ** BigInt(e), 0n));

const v2 = (x) => { let c = 0; x = x < 0n ? -x : x; while (x % 2n === 0n) { x /= 2n; c++; } return c; };
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a < 0n ? -a : a; };
let madeR = 0, exactR = 0, largeT = 0;
while (madeR < COLUMNS) {
  const a = 3 + Number(rand(24n));
  const u = 1n + 2n * rand(30000n);
  if (u % 3n === 0n) continue;
  const n = 3n * (1n << BigInt(a)) * u;
  if (n % 72n !== 48n) continue;
  const comps = factorRough(u).map((q) => [0n, q]);
  const row = (t, labels) => factorRough(n - t).map((q) => [labels[Number(rand(BigInt(labels.length)))], q]);
  const r1 = row(1n, [0n, 1n]), r2 = row(2n, [0n, 1n, 2n]), r3c = row(3n, [0n, 1n, 2n, 3n]);
  let I = 1n;
  for (const [lab, q] of r3c) if (lab === 1n || lab === 2n) I *= q;
  const t = Number(rand(BigInt(a)));                         // 0 <= t < a
  const [j0, M] = crt([...comps, ...r1, ...r2, ...r3c, [1n << BigInt(t), 1n << BigInt(t + 1)]]);
  const j = j0 + M * rand(5n);
  assert.equal(v2(j), t);
  const H = j * (n - j), R = RH(n, H);
  let go = gcd(n, j); while (go % 2n === 0n) go /= 2n;
  assert.equal(go % u, 0n);
  const e2 = Math.min(6 * t, a) + 2;
  const divisor = (1n << BigInt(e2)) * go * (n - 1n) ** 3n * ((n - 2n) / 2n) ** 2n * I;
  assert.equal(R % divisor, 0n, `R: n=${n} j=${j}`);
  if (6 * t < a) { assert.equal(v2(R), 6 * t + 2); exactR++; } else largeT++;
  madeR++;
}


console.log(`Polynomials: restrictions, expansions and multiplicities of T, U, P2 = T(j-1)(2n-2-j), P3 = jU checked`);
console.log(`R: identity in H, R(0,j) = 12j^6, multiplicities, monotonicity and positivity at H = n^2/4 checked; ${madeR} constructed columns (exact v2 = 6t+2 on ${exactR}, 6t >= a on ${largeT})`);
console.log(`Three-adic lower bounds min(4s, b+1) for T and min(4s+min(s,2), b+2) for U checked for 1 <= s <= b <= 30`);
console.log(`Size bounds checked at ${sizeChecks} points; constants 27n and 1130n checked at n = 48`);
console.log(`Constructed class-48 columns: ${made}; interior-label checks ${tally.interior} (v3(T) = 4s exactly on ${tally.exactT}), endpoint-label checks ${tally.endpoint} (v3(U) = 4s + min(s,2) on ${tally.exactU})`);
