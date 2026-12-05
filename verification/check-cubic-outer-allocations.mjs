import assert from "node:assert/strict";
import { gcd, inverse, jacobi, mod, orderOfTwo, powerMod } from "./exact-modular.mjs";

const maximumFactorProduct = Number(process.argv[2] || 97); // 99 adds the orbit-checked branch below
const primeLimit = 100_000;
const maximumPeriod = 100_000_000_000;
const maximumResidues = 40_000;
const refinementRounds = 14;
const additionalRounds = 8;

function factor(value) {
  const factors = [];
  for (let prime = 2; prime * prime <= value; prime += prime === 2 ? 1 : 2) {
    let order = 0;
    while (value % prime === 0) {
      value /= prime;
      order++;
    }
    if (order) factors.push({ prime, order });
  }
  if (value > 1) factors.push({ prime: value, order: 1 });
  return factors;
}

function orderAtPrime(prime) {
  let order = prime - 1;
  for (const { prime: divisor } of factor(order)) {
    while (order % divisor === 0 && powerMod(2, order / divisor, prime) === 1) {
      order /= divisor;
    }
  }
  return order;
}

function divisors(value) {
  const result = [1];
  for (const { prime, order } of factor(value)) {
    const previous = result.slice();
    for (let exponent = 1; exponent <= order; exponent++) {
      for (const divisor of previous) result.push(divisor * prime ** exponent);
    }
  }
  return result.sort((a, b) => a - b);
}

function primePeriods() {
  const composite = new Uint8Array(primeLimit + 1);
  const periods = [];
  for (let p = 2; p <= primeLimit; p++) {
    if (composite[p]) continue;
    for (let multiple = p * p; multiple <= primeLimit; multiple += p) composite[multiple] = 1;
    if (p > 2) periods.push({ p, order: orderAtPrime(p) });
  }
  return periods;
}

function initialResidues({ m, v, t, sign, a, b }, period) {
  const residues = [];
  for (let d = 0; d < period; d++) {
    const z = sign * v * powerMod(2, d, m * m);
    if (mod(t * (z + 1) - m, a * a) === 0 && mod(t * (z - 1) - m, b * b) === 0) {
      residues.push(d);
    }
  }
  return residues;
}

function passesSquareTest({ m, v, t, sign }, d, { p, order, reciprocal }) {
  const z = mod(sign * v * powerMod(2, d % order, p), p);
  const square = z * z % p;
  const factor = mod(t * (square - 1) - m * z + m, p);
  const numerator = mod((2 * square - 1) * factor, p);
  const value = mod(1 + 4 * numerator * reciprocal, p);
  return value === 0 || powerMod(value, (p - 1) / 2, p) === 1;
}

// The search order only selects tests. Each accepted refinement checks a whole period.
function chooseTest(branch, state, candidates) {
  let best;
  for (const candidate of candidates) {
    if (state.used.has(candidate.p)) continue;
    const lift = candidate.order / gcd(state.period, candidate.order);
    if (lift * state.residues.length > maximumResidues ||
        lift > Math.floor(maximumPeriod / state.period) ||
        lift > (best ? best.lift * 3 + 12 : 500)) continue;
    const period = state.period * lift;
    const residues = [];
    for (const start of state.residues) {
      for (let d = start; d < period; d += state.period) {
        if (passesSquareTest(branch, d, candidate)) residues.push(d);
      }
    }
    if (!residues.length) return { p: candidate.p, period, residues };
    if (residues.length === state.residues.length * lift) continue;
    const score = residues.length + lift / 2;
    if (!best || score < best.score) best = { p: candidate.p, period, residues, lift, score };
  }
  return best;
}

function applyTests(branch, state, candidates, rounds) {
  for (let step = 0; step < rounds && state.residues.length; step++) {
    const next = chooseTest(branch, state, candidates);
    if (!next) return;
    state.period = next.period;
    state.residues = next.residues;
    state.used.add(next.p);
  }
}

function quartic({ m, t }, z) {
  const x = BigInt(z);
  const product = BigInt(m);
  return product * (product + 4n * (2n * x * x - 1n) *
    (BigInt(t) * (x * x - 1n) - product * x + product));
}

function checkJacobiCycle(constant, period) {
  const maximumExactConstant = BigInt(Number.MAX_SAFE_INTEGER) / 4n;
  if (constant <= 1n || constant % 2n === 0n || constant > maximumExactConstant) {
    return false;
  }
  let oddPart = period;
  let twoOrder = 0;
  while (oddPart % 2 === 0) {
    oddPart /= 2;
    twoOrder++;
  }
  if (twoOrder < 1) return false;

  let radical = 1;
  let squarefree = 1;
  let exponentPeriod = 1;
  for (const { prime, order } of factor(Number(constant))) {
    radical *= prime;
    if (order % 2 !== 0) squarefree *= prime;
    const primeOrder = orderAtPrime(prime);
    exponentPeriod = exponentPeriod / gcd(exponentPeriod, primeOrder) * primeOrder;
  }
  if (squarefree === 1) return false;
  const witnesses = divisors(oddPart);
  const bigPeriod = BigInt(exponentPeriod);
  const seen = new Set();
  for (let residue = powerMod(2, twoOrder, exponentPeriod); !seen.has(residue);
    residue = 2 * residue % exponentPeriod) {
    if (seen.size >= 15000000) return false; // too long a cycle for this check; see check-cubic-m99-jacobi.mjs
    seen.add(residue);
    const works = witnesses.some((divisor) => {
      const exponent = Number(BigInt(residue) * BigInt(divisor) % bigPeriod);
      const modulusResidue = mod(1 + powerMod(2, exponent, radical), radical);
      return gcd(radical, modulusResidue) === 1 && jacobi(modulusResidue, squarefree) === -1;
    });
    if (!works) return false;
  }
  return true;
}

function smallRowForProgression(branch, { period, residues }) {
  const seed = Math.min(...residues);
  if (seed > 10) return null;
  const x = branch.v * 2 ** seed;
  if (x > branch.m + 1) return null;
  const commonPeriod = residues.reduce((common, d) => gcd(common, d - seed), period);
  if (!checkJacobiCycle(quartic(branch, -branch.sign * x), commonPeriod)) return null;
  return 2 * x * x;
}

function* parameters(m) {
  for (let v = 1; 2 * v + 1 <= m; v += 2) {
    for (let t = 1; t < 2 * m; t += 2) {
      if (gcd(t, m) !== 1 || (t - m) % v !== 0) continue;
      for (const a of divisors(m)) {
        const b = m / a;
        if (gcd(a, b) !== 1) continue;
        for (const sign of [-1, 1]) yield { m, v, t, sign, a, b };
      }
    }
  }
}

function checkThirdRootReciprocity() {
  let comparisons = 0;
  for (let A = -40; A <= 40; A += 4) {
    for (let B = -39; B <= 39; B += 2) {
      const common = gcd(Math.abs(A), Math.abs(B));
      const a = A / common;
      const b = B / common;
      const norm = a * a - a * b + b * b;
      for (let q = 2; q <= 10; q++) {
        const T = 2 ** q;
        const N = T * T + T + 1;
        const factor = jacobi(N, common);
        assert.ok(jacobi(A * T + B, N) === factor * jacobi(a * T + b, norm));
        assert.ok(jacobi(-A * T + B - A, N) === factor * jacobi(-a * T + b - a, norm));
        comparisons += 2;
      }
    }
  }
  console.log(`Third-root reciprocity checked on ${comparisons} signed examples`);
}

// Every odd m carries exact points of (16) that pass every congruence and square test.
// With K = m - 1 = v 2^d0 (v odd): family I is (v, t, sign, a, b) = (v, 1, +1, m, 1) at Z = K, x = 0;
// family II is (v, 2m - 1, -1, 1, m) at Z = -K, x = n; family III, when m + 1 = 2^k, is (1, 2m - 1, -1, m, 1)
// at Z = -(m + 1), x = n - 1. Here n = 2Z^2 and w = m(2x - 1) in (16).
function oddPart(value) {
  let d = 0;
  while (value % 2 === 0) { value /= 2; d++; }
  return { odd: value, d };
}

function algebraicFamily({ m, v, t, sign, a, b }) {
  const { odd, d } = oddPart(m - 1);
  if (v === odd && t === 1 && sign === 1 && a === m) return { name: "I", d, z: m - 1, x: 0n };
  if (v === odd && t === 2 * m - 1 && sign === -1 && b === m) {
    return { name: "II", d, z: -(m - 1), x: 2n * BigInt(m - 1) ** 2n };
  }
  const { odd: odd1, d: d1 } = oddPart(m + 1);
  if (odd1 === 1 && v === 1 && t === 2 * m - 1 && sign === -1 && a === m) {
    return { name: "III", d: d1, z: -(m + 1), x: 2n * BigInt(m + 1) ** 2n - 1n };
  }
  return null;
}

function checkFamilyPoints() {
  let points = 0;
  for (let m = 3; m <= 1001; m += 2) {
    for (const branch of parameters(m)) {
      const family = algebraicFamily(branch);
      if (!family) continue;
      const w = BigInt(m) * (2n * family.x - 1n);
      assert.equal(quartic(branch, family.z), w * w);
      assert.equal(family.z, branch.sign * branch.v * 2 ** family.d);
      assert.deepEqual(initialResidues(branch, orderOfTwo(m * m)), [family.d % orderOfTwo(m * m)]);
      points++;
    }
  }
  console.log(`Algebraic families I-III: ${points} exact points of (16) for odd 3 <= m <= 1001, each in its branch's only initial residue`);
}

checkThirdRootReciprocity();
checkFamilyPoints();
const primeData = primePeriods();
let initialBranches = 0;
let periodicExclusions = 0;
let jacobiExclusions = 0;
let orbitExclusions = 0;
let largestSmallRow = 0;
// Family II at m = 99 leaves d = 1 mod 23094720000; its Jacobi orbit of 19,032,486 states is checked separately by
// check-cubic-m99-jacobi.mjs, which needs the containing period to be a multiple of 2^9 * 45106875 and the seed d = 1.
const orbitChecked = { key: "99,49,197,-1,1,99", seed: 1, period: 23094720000 };
const open = [];
const familyCounts = { I: 0, II: 0, III: 0 };
for (let m = 7; m <= maximumFactorProduct; m += 2) {
  const initialPeriod = orderOfTwo(m * m);
  const candidates = primeData.filter(({ p }) => m % p !== 0).map(({ p, order }) =>
    ({ p, order, reciprocal: inverse(m % p, p) }));
  for (const branch of parameters(m)) {
    const state = { period: initialPeriod, residues: initialResidues(branch, initialPeriod), used: new Set() };
    if (!state.residues.length) continue;
    initialBranches++;
    applyTests(branch, state, candidates, refinementRounds);
    let smallRow = state.residues.length ? smallRowForProgression(branch, state) : null;
    if (state.residues.length && smallRow === null) {
      applyTests(branch, state, candidates, additionalRounds);
      smallRow = state.residues.length ? smallRowForProgression(branch, state) : null;
    }
    if (!state.residues.length) periodicExclusions++;
    else if (smallRow !== null) {
      jacobiExclusions++;
      const family = algebraicFamily(branch);
      assert.ok(family && Math.min(...state.residues) === family.d, `Jacobi branch outside families I-III at m=${branch.m}`);
      familyCounts[family.name]++;
      largestSmallRow = Math.max(largestSmallRow, smallRow);
    } else {
      const key = [branch.m, branch.v, branch.t, branch.sign, branch.a, branch.b].join(",");
      const seed = Math.min(...state.residues);
      const common = state.residues.reduce((g, d) => gcd(g, d - seed), state.period);
      if (key === orbitChecked.key && seed === orbitChecked.seed && common % orbitChecked.period === 0) {
        assert.equal(algebraicFamily(branch).name, "II");
        familyCounts.II++;
        orbitExclusions++;
        largestSmallRow = Math.max(largestSmallRow, 2 * (branch.v * 2) ** 2);
      } else open.push({ branch, period: state.period, residues: state.residues.slice(0, 20) });
    }
  }
}
assert.deepEqual(open, []);
assert.equal(initialBranches, periodicExclusions + jacobiExclusions + orbitExclusions);
console.log(`Outer allocations m=7..${maximumFactorProduct}: ${initialBranches} branches after the initial congruences`);
console.log(`${periodicExclusions} excluded by periodic square tests, ${jacobiExclusions} reduced to rows n <= ${largestSmallRow} by Jacobi cycles` +
  (orbitExclusions ? `, ${orbitExclusions} by the separate orbit check (node verification/check-cubic-m99-jacobi.mjs)` : ""));
const oddProducts = (maximumFactorProduct - 7) / 2 + 1;
const powerOfTwoMinusOne = [7, 15, 31, 63, 127].filter((m) => m <= maximumFactorProduct).length;
assert.deepEqual(familyCounts, { I: oddProducts, II: oddProducts, III: powerOfTwoMinusOne });
console.log(`The square tests retain exactly the algebraic families: I ${familyCounts.I}, II ${familyCounts.II}, III ${familyCounts.III}`);
