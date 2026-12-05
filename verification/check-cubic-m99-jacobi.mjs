// Jacobi orbit for the hard progression at allocation product m = 99 (quick task Q1, 5 December 2026).
//
// The branch (m, v, t, sign, a, b) = (99, 49, 197, -1, 1, 99) is family II of Proposition 7 in the cubic note.
// The square tests leave the containing progression d = 1 mod P with P = 23094720000 = 2^9 * 45106875, and d = 1
// is the algebraic point Z = -98, an inadmissible column. For d != 1 put r = v_2(d - 1) >= 9 and, for any positive
// divisor e of 45106875, N = 2^(2^r e) + 1. Then (d - 1)/(2^r e) is odd, so 2^d = -2 (mod N), Z = -sign*49*2^d = -98
// (mod N), and the square equation w^2 = c (mod N) holds with c the right side of (16) at Z = 98:
//     c = 14315869236537 = 3^4 * 11^2 * 19 * 76876523.
// If gcd(N, c) = 1 and the Jacobi symbol (N / 19*76876523) = -1, reciprocity (N = 1 mod 4) gives (c / N) = -1,
// a contradiction. This script checks that for every r >= 9 some divisor e works. The states 2^(2^r) modulo 19 and
// modulo 76876523 are purely periodic in r, so one full cycle of the pair suffices.
//
// Usage: node verification/check-cubic-m99-jacobi.mjs   (about a minute; allocates a 9.6 MB residue table)

import assert from "node:assert/strict";

const m = 99n, v = 49n, t = 197n, sign = -1n;
const quartic = (x) => m * (m + 4n * (2n * x * x - 1n) * (t * (x * x - 1n) - m * x + m));
const c = quartic(-sign * v * 2n);
assert.equal(c, 14315869236537n);
assert.equal(c, 3n ** 4n * 11n ** 2n * 19n * 76876523n);
assert.equal(c / (m * m), 1n + 8n * 98n * 97n * (2n * 98n * 98n - 1n)); // the family II constant 1460653937
const P = 23094720000, ODD = 45106875;
assert.equal(P, 2 ** 9 * ODD);

const p1 = 19, p2 = 76876523;
const mulmod = (a, b, p) => ((a * (b >>> 13)) % p * 8192 + a * (b & 8191)) % p; // exact for p < 2^27
const powmod = (a, e, p) => { let r = 1; a %= p; while (e > 0) { if (e & 1) r = mulmod(r, a, p); a = mulmod(a, a, p); e = Math.floor(e / 2); } return r; };
function isPrime(n) { for (let q = 2; q * q <= n; q++) if (n % q === 0) return false; return true; }
assert.ok(isPrime(p1) && isPrime(p2));
function order(p) { let o = p - 1; for (let q = 2; q <= o; q++) { if (!isPrime(q) || (p - 1) % q) continue; while (o % q === 0 && powmod(2, o / q, p) === 1) o /= q; } return o; }
// Coprimality: at each prime of c the order of two has two-adic order one, so 2^(2^r e) = -1 never holds for r >= 1.
for (const p of [3, 11, p1, p2]) { const o = order(p); assert.equal(o % 2, 0); assert.notEqual(o % 4, 0, `order at ${p}`); }

// quadratic residues modulo p2 as a bit table
const qr = new Uint8Array((p2 >>> 3) + 1);
for (let x = 1, sq = 1; x <= (p2 - 1) / 2; x++) { sq = (sq + 2 * x - 1) % p2; qr[sq >>> 3] |= 1 << (sq & 7); } // sq = x^2
const legendre2 = (a) => (a === 0 ? 0 : (qr[a >>> 3] >> (a & 7)) & 1 ? 1 : -1);
const legendre1 = (a) => { a %= p1; if (a === 0) return 0; return powmod(a, (p1 - 1) / 2, p1) === 1 ? 1 : -1; };

const divisors = [];
for (let d = 1; d <= ODD; d += 2) if (ODD % d === 0) divisors.push(d);
assert.equal(divisors.length, 90);
assert.equal(3 ** 8 * 5 ** 4 * 11, ODD);

let x1 = powmod(2, 512, p1), x2 = powmod(2, 512, p2); // r = 9
const start1 = x1, start2 = x2;
let states = 0, tries = 0;
do {
  let found = false;
  for (const e of divisors) {
    tries++;
    const s = legendre1(1 + powmod(x1, e, p1)) * legendre2((1 + powmod(x2, e, p2)) % p2);
    if (s === -1) { found = true; break; }
  }
  assert.ok(found, `no witness at state ${states}`);
  states++;
  x1 = mulmod(x1, x1, p1); x2 = mulmod(x2, x2, p2);
} while (x1 !== start1 || x2 !== start2);
console.log(`m = 99, family II: the pair (2^(2^r) mod 19, mod 76876523) has period ${states} from r = 9;`);
console.log(`every state has a divisor e of 45106875 with Jacobi symbol -1 (${tries} symbol evaluations).`);
assert.equal(states, 19032486);
console.log("All checks passed.");
