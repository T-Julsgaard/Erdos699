// Replay for the bounded-(e, r) sector at index three (queue item B2, 5 December 2026).
//
// For a cubic column put e = H_1/(Q_1 B^2) = bd, r = H/(Q_1 A), Y = D/(2B). Then
//   (30)  lam (e B^2 + lam)^2 - e r (2 e B^3 + 2 lam B + r) = lam r^2 Y^2,   n - 2 = 2B(eB^2 + lam)/r,
// and Z = lam(eB^2 + lam)/r - eB satisfies Z^2 = e^2 B^2 + lam^2 Y^2 + lam e.
// With alpha = lam (j-1)/B - eB and delta = lam (k-1)/B - eB (session two):
//   alpha delta = e(eB^2 + lam),  alpha + delta + 2eB = 2 lam A,  r = 2 lam alpha delta / (e(alpha + delta + 2eB)).
//
// Sections:
//   1. the identities, exactly, as rational functions of (n, j, B, lam) at 4,000 grid points
//      (each side is a polynomial of degree at most 12 after clearing denominators);
//   2. the discriminant of P(B) = lam e^2 B^4 - 2e^2 r B^3 + 2lam^2 e B^2 - 2lam e r B + lam^3 - e r^2,
//      which equals -16 e^9 r^6 (27 e r^2 - 16 lam^3), checked at 400 integer points (e, r, lam),
//      and the three degenerate factorizations at lam = 3, e r^2 = 16;
//   3. a bounded search for integral points with 1 <= e, r <= ER, odd 3 <= B <= BMAX and 4 | n.
//
// Usage: node verification/check-cubic-bounded-bd.mjs [ER=40] [BMAX=50000]

const ER = Number(process.argv[2] || 40), BMAX = Number(process.argv[3] || 50000);
const assert = (c, m) => { if (!c) throw new Error('FAILED: ' + m); };
const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
class Q { constructor(p, q = 1n) { if (q < 0n) { p = -p; q = -q; } const g = gcd(p, q) || 1n; this.p = p / g; this.q = q / g; }
  add(o) { return new Q(this.p * o.q + o.p * this.q, this.q * o.q); } sub(o) { return new Q(this.p * o.q - o.p * this.q, this.q * o.q); }
  mul(o) { return new Q(this.p * o.p, this.q * o.q); } div(o) { return new Q(this.p * o.q, this.q * o.p); } eq(o) { return this.p === o.p && this.q === o.q; } }
const q = x => new Q(BigInt(x));

// ---------- 1. identities ----------
let cnt = 0;
for (const lam of [1, 2, 3, 5]) for (let n = 7; n < 27; n++) for (let j = 2; j < n - 2; j += 1) for (const B of [1, 2, 3, 7, 11]) {
  if (cnt >= 4000) break;
  const N = q(n), J = q(j), K = N.sub(J), L = q(lam), b = q(B);
  const H = J.mul(K), H1 = J.sub(q(1)).mul(K.sub(q(1))), Q1 = N.sub(q(1)).div(L), A = N.sub(q(2)).div(q(2).mul(b));
  const e = H1.div(Q1.mul(b).mul(b)), r = H.div(Q1.mul(A)), Y = N.sub(q(2).mul(J)).div(q(2).mul(b));
  const S = e.mul(b).mul(b).add(L);
  const lhs = L.mul(S).mul(S).sub(e.mul(r).mul(q(2).mul(e).mul(b).mul(b).mul(b).add(q(2).mul(L).mul(b)).add(r)));
  assert(lhs.eq(L.mul(r).mul(r).mul(Y).mul(Y)), `(30) at n=${n} j=${j}`);
  assert(q(2).mul(b).mul(S).div(r).eq(N.sub(q(2))), 'n-2');
  const Z = L.mul(S).div(r).sub(e.mul(b));
  assert(Z.mul(Z).eq(e.mul(e).mul(b).mul(b).add(L.mul(L).mul(Y).mul(Y)).add(L.mul(e))), 'conic');
  const al = L.mul(J.sub(q(1))).div(b).sub(e.mul(b)), de = L.mul(K.sub(q(1))).div(b).sub(e.mul(b)), s2 = al.add(de).add(q(2).mul(e).mul(b));
  assert(al.mul(de).eq(e.mul(S)), 'alpha delta'); assert(s2.eq(q(2).mul(L).mul(A)), 'alpha + delta');
  if (e.p !== 0n && s2.p !== 0n) assert(r.eq(q(2).mul(L).mul(al).mul(de).div(e.mul(s2))), 'r from alpha, delta');
  cnt++;
}
console.log(`1. (30), n - 2 = 2B(eB^2+lam)/r, the conic and the (alpha, delta) identities hold at ${cnt} rational points`);

// ---------- 2. discriminant ----------
// discriminant of a quartic a4 x^4 + a3 x^3 + a2 x^2 + a1 x + a0 (standard formula)
function disc4(a, b, c, d, e0) {
  return 256n * a ** 3n * e0 ** 3n - 192n * a ** 2n * b * d * e0 ** 2n - 128n * a ** 2n * c ** 2n * e0 ** 2n + 144n * a ** 2n * c * d ** 2n * e0
    - 27n * a ** 2n * d ** 4n + 144n * a * b ** 2n * c * e0 ** 2n - 6n * a * b ** 2n * d ** 2n * e0 - 80n * a * b * c ** 2n * d * e0
    + 18n * a * b * c * d ** 3n + 16n * a * c ** 4n * e0 - 4n * a * c ** 3n * d ** 2n - 27n * b ** 4n * e0 ** 2n + 18n * b ** 3n * c * d * e0
    - 4n * b ** 3n * d ** 3n - 4n * b ** 2n * c ** 3n * e0 + b ** 2n * c ** 2n * d ** 2n;
}
const coeffs = (L, E, R) => [L * E * E, -2n * E * E * R, 2n * L * L * E, -2n * L * E * R, L ** 3n - E * R * R];
let dn = 0;
for (let e = 1n; e <= 10n; e++) for (let r = 1n; r <= 20n; r++) for (const L of [1n, 3n]) {
  assert(disc4(...coeffs(L, e, r)) === -16n * e ** 9n * r ** 6n * (27n * e * r * r - 16n * L ** 3n), 'discriminant'); dn++;
}
const P = (L, E, R, B) => coeffs(L, E, R).reduce((s, c, i) => s + c * B ** BigInt(4 - i), 0n);
for (const [e, r, c, Q2] of [[16n, 1n, 4n, [48n, -8n, 11n]], [4n, 2n, 2n, [12n, -4n, 11n]], [1n, 4n, 1n, [3n, -2n, 11n]]])
  for (let B = -20n; B <= 20n; B++) assert(P(3n, e, r, B) === (c * B - 1n) ** 2n * (Q2[0] * B * B + Q2[1] * B + Q2[2]), 'degenerate');
console.log(`2. discriminant formula at ${dn} points; three degenerate factorizations 3P = 3(cB-1)^2 q(B), with 3q(B) = (3cB-1)^2 + 32`);
for (const [c, Q2] of [[4n, [48n, -8n, 11n]], [2n, [12n, -4n, 11n]], [1n, [3n, -2n, 11n]]])
  for (let B = -20n; B <= 20n; B++) assert(3n * (Q2[0] * B * B + Q2[1] * B + Q2[2]) === (3n * c * B - 1n) ** 2n + 32n, 'Pell form');

// ---------- 3. bounded point search ----------
const isqrt = v => { if (v < 2n) return v; let x = BigInt(Math.floor(Math.sqrt(Number(v)))); while (x * x > v) x--; while ((x + 1n) * (x + 1n) <= v) x++; return x; };
const M1 = 64 * 63 * 65, M2 = 11 * 13 * 17 * 19;
const sq = [M1, M2].map(m => { const s = new Uint8Array(m); for (let x = 0; x < m; x++) s[(x * x) % m] = 1; return s; });
const pm = (lam, e, r, B, m) => { const b = B % m; const t = [lam * e * e % m * b % m * b % m * b % m * b, -2 * e * e * r % m * b % m * b % m * b, 2 * lam * lam * e % m * b % m * b, -2 * lam * e * r % m * b, lam ** 3 - e * r * r];
  let s = 0; for (const x of t) s = ((s + x % m) % m + m) % m; return s * lam % m; };
const found = [];
for (const lam of [1, 3]) for (let e = 1; e <= ER; e++) for (let r = 1; r <= ER; r++) for (let B = 3; B <= BMAX; B += 2) {
  if ((2 * B % r) * ((e * (B % r) % r * (B % r) + lam) % r) % r) continue;
  if (!sq[0][pm(lam, e, r, B, M1)] || !sq[1][pm(lam, e, r, B, M2)]) continue;
  const b = BigInt(B), E = BigInt(e), R = BigInt(r), L = BigInt(lam);
  const v = L * P(L, E, R, b); if (v < 0n) continue;
  const w = isqrt(v); if (w * w !== v || w % (L * R) !== 0n) continue;
  const n = 2n + 2n * b * (E * b * b + L) / R; if (n % 4n !== 0n) continue;
  const Y = w / (L * R), j = n / 2n - b * Y;
  let h = 0n, u = n; while (u % 2n === 0n) { u /= 2n; h++; }
  found.push(`lam=${lam} e=${e} r=${r} B=${B} n=${n} j=${j} h=${h} u=${u} dyadic=${3n * u ** 3n < 2n ** h}`);
}
console.log(`3. integral points with e, r <= ${ER}, odd B <= ${BMAX}, 4 | n:`); for (const f of found) console.log('   ' + f);
assert(found.every(f => f.endsWith('dyadic=false')), 'a dyadic row appeared');
console.log('All checks passed.');
