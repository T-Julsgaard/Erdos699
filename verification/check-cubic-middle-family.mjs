// Replay for the rational family of relaxed cubic columns (queue item B1, 5 December 2026).
//
//   n(y) = (2y^3 - 9y^2 + 9y + 4)/2,   j(y) = (y-2)(y+1)(2y-3)/6,   k = n - j.
//
// Sections:
//   1. the nine factorizations and the Bezout identity, exactly, by evaluation at 41 points
//      (all polynomials have degree at most 5, so 41 points prove each identity);
//   2. the three-adic class y = 8 mod 9;
//   3. a direct check of every low label at p >= 5 and at an active three on rows one and two,
//      for all y = 8 mod 9 with 8 <= y <= YMAX, by factoring n-1 and n-2 directly;
//      it also records the group sizes and evaluates the four lines of (22) with v = W = L = 1;
//   4. the family members with n = 2^h or 3*2^h, through h <= HMAX, by the two 2-adic roots of 2n(y).
//
// Usage: node verification/check-cubic-middle-family.mjs [YMAX=20000] [HMAX=2000]

const YMAX = Number(process.argv[2] || 20000);
const HMAX = Number(process.argv[3] || 2000);
const assert = (c, m) => { if (!c) throw new Error('FAILED: ' + m); };

// ---------- 1. identities ----------
const F = y => 2n * y ** 3n - 9n * y ** 2n + 9n * y + 4n;            // 2n(y)
const J = y => (y - 2n) * (y + 1n) * (2n * y - 3n);                    // 6j(y)
const V = y => 2n * y * y - 5n * y - 1n;
for (let i = -20n; i <= 20n; i++) {
  const y = i, twoN = F(y), sixJ = J(y);
  // multiply through by 6 so that everything is an integer polynomial identity
  const N6 = 3n * twoN, j6 = sixJ, k6 = N6 - j6;                       // 6n, 6j, 6k
  assert(2n * (N6 - 6n) === 6n * (y - 2n) * V(y), 'n-1');
  assert(2n * (N6 - 12n) === 6n * y * (y - 3n) * (2n * y - 3n), 'n-2');
  assert(j6 - 6n === y * V(y), 'j-1');
  assert(j6 - 12n === (y - 3n) * (2n * y * y + y + 2n), 'j-2');
  assert(k6 === 2n * (y - 3n) * V(y), 'k');
  assert(k6 - 6n === 2n * y * (y - 2n) * (2n * y - 7n), 'k-1');
  assert(k6 - 12n === 2n * (2n * y - 3n) * (y * y - 4n * y + 1n), 'k-2');
  assert((2n * y * y + y - 2n) * twoN + (-2n * y * y + 3n * y + 4n) * sixJ === 16n, 'Bezout');
}
console.log('1. nine factorizations and (2y^2+y-2)*2n + (-2y^2+3y+4)*6j = 16 hold identically');

// ---------- helpers ----------
const v = (x, p) => { let e = 0; while (x % p === 0n) { x /= p; e++; } return e; };
function factorSmall(x) {                    // x a Number < 2^53 with all prime factors found by trial division
  const out = new Map(); let m = x;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) while (m % p === 0) { out.set(p, (out.get(p) || 0) + 1); m /= p; }
  if (m > 1) out.set(m, (out.get(m) || 0) + 1);
  return out;
}
function factorProduct(parts) {             // factor a product given by its polynomial factors
  const out = new Map();
  for (const x of parts) for (const [p, e] of factorSmall(Math.abs(x))) out.set(p, (out.get(p) || 0) + e);
  return out;
}

// ---------- 2. three-adic class ----------
for (let r = 0n; r < 81n; r++) {
  if (r % 9n !== 8n) continue;
  for (let y = r + 81n; y < r + 81n * 30n; y += 81n) {
    assert(v(y - 2n, 3n) === 1 && v(V(y), 3n) === 1 && v(y + 1n, 3n) >= 2, '3-adic n-1, j');
    assert(v(y * (y - 3n) * (2n * y - 3n), 3n) === 0 && F(y) % 3n !== 0n, '3-adic n-2, n');
  }
}
console.log('2. y = 8 mod 9: 9 || n-1 with j = 0 mod 9, and 3 divides neither n nor n-2');

// ---------- 3. direct label check ----------
let members = 0, all22 = 0, Bexact = 0, worst = 1;
for (let yi = 8; yi <= YMAX; yi += 9) {
  const y = BigInt(yi);
  const n = F(y) / 2n, j = J(y) / 6n, k = n - j;
  assert(F(y) % 2n === 0n && J(y) % 6n === 0n && j >= 4n && 2n * j <= n, 'range ' + yi);
  // rows one and two, factored through their polynomial factors and merged
  const row1 = factorProduct([yi - 2, Number(V(y))]); row1.set(2, (row1.get(2) || 0) - 1);
  const row2 = factorProduct([yi, yi - 3, 2 * yi - 3]); row2.set(2, (row2.get(2) || 0) - 1);
  let U = 1n, Vg = 1n, C0 = 1n, B = 1n, C2 = 1n;
  for (const [p, e] of row1) {
    if (p === 2 || e === 0) continue;
    if (p === 3 && e < 2) continue;                       // inactive single three
    const q = BigInt(p) ** BigInt(e), r = j % q;
    assert(r === 0n || r === 1n, `row one label y=${yi} q=${q}`);
    if (p >= 5) (r === 0n ? (U *= q) : (Vg *= q));
  }
  for (const [p, e] of row2) {
    if (p === 2 || e === 0) continue;
    if (p === 3 && e < 2) continue;
    const q = BigInt(p) ** BigInt(e), r = j % q;
    assert(r === 0n || r === 1n || r === 2n, `row two label y=${yi} q=${q}`);
    if (p >= 5) { if (r === 0n) C0 *= q; else if (r === 1n) B *= q; else C2 *= q; }
  }
  members++;
  let yo = y; while (yo % 2n === 0n) yo /= 2n;
  if (B === yo) Bexact++;
  // the four lines of (22) with v = W = L = 1 and lambda = 1 (9 divides n-1 here)
  const t = v(j, 2n), s = v((j - 1n) * (k - 1n), 2n);
  const Nn = Number(n), Bn = Number(B);
  const lines = [4 ** t <= Bn * Nn * Nn / (2 * (Nn - 1) * (Nn - 2)),
                 16 ** t * Bn < Nn / 2,
                 2 ** s * Bn * Bn <= (Nn - 2) ** 2 / (4 * (Nn - 1)),
                 2 ** s < 3 * Bn * Nn * Nn / (2 * (Nn - 1) * (Nn - 2))];
  if (lines.every(Boolean)) all22++;
  worst = Math.min(worst, Math.log(Bn) / Math.log(Nn));
}
assert(Bexact === members, 'B equals the odd part of y');
console.log(`3. ${members} members with 8 <= y <= ${YMAX}, y = 8 mod 9: every low label holds on rows one and two;`);
console.log(`   B is the odd part of y in all of them; ${all22} satisfy all four lines of (22) with v = W = L = 1`);

// ---------- 4. dyadic members ----------
function twoAdicRoot(r0, prec) {
  let y = BigInt(r0), m = 2n;
  const M = 1n << BigInt(prec);
  while (m < M) { m *= 2n; if (F(y) % m !== 0n) y += m / 2n; assert(F(y) % m === 0n, 'Hensel'); }
  return y;
}
const dy = new Set();
for (const r0 of [0, 1]) {
  const th = twoAdicRoot(r0, HMAX + 2);
  for (let h = 1; h <= HMAX; h++) {
    const M = 1n << BigInt(h + 1), r = th % M;
    for (const y of [r, r - M]) { const w = F(y); if (w > 0n && w % M === 0n && (w / M === 1n || w / M === 3n)) dy.add(`y=${y} n=${w / 2n}`); }
  }
}
console.log(`4. members with n = 2^h or 3*2^h and h <= ${HMAX}: ${[...dy].join(', ')}`);
console.log('All checks passed.');
