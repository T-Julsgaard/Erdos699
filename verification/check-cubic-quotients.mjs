import assert from "node:assert/strict";
import { gcd, inverse, jacobi, mod, orderOfTwo as order, powerMod } from "./exact-modular.mjs";

function components(value) {
  const result = [];
  for (let p = 2; p * p <= value; p++) {
    let power = 1;
    while (value % p === 0) {
      value /= p;
      power *= p;
    }
    if (p >= 3 && power > 1 && power !== 3) result.push({ p, power });
  }
  if (value >= 5) result.push({ p: value, power: value });
  return result;
}

function* rowOne(n, parts) {
  const modulus = parts.reduce((a, { power }) => a * power, 1);
  let residues = [0];
  for (const { power } of parts) {
    const cofactor = modulus / power;
    const idempotent = cofactor * inverse(cofactor % power, power);
    residues = residues.concat(residues.map((a) => (a + idempotent) % modulus));
  }
  for (const a of residues) {
    for (let j = a; 2 * j <= n; j += modulus) if (j >= 4) yield j;
  }
}

function digitsPass(n, j, p) {
  while (j > 0) {
    if (j % p > n % p) return false;
    n = Math.floor(n / p);
    j = Math.floor(j / p);
  }
  return true;
}

function rowLift(numerator, parts) {
  let lift = 1n;
  for (const { p, power } of parts) {
    let tail = numerator / power - 1;
    if (tail === 0) continue;
    while (tail % p === 0) {
      lift *= BigInt(p);
      tail /= p;
    }
  }
  return lift;
}

function rowBound(n, u, parts) {
  const row = BigInt(n);
  const cofactor = BigInt(u);
  const exceptionalThree = [n, n - 1].some((value) => value % 3 === 0 && value % 9 !== 0);
  const right = (exceptionalThree ? 27n : 1n) * row ** 4n;
  const left = 128n * (row - 1n) ** 3n * cofactor ** 4n;
  const mass = rowLift(n, parts[0]) ** 2n * rowLift(n - 1, parts[1]);
  return { cofactorPass: left <= right, liftPass: left * mass <= right };
}

function replay(limit) {
  let rows = 0;
  let cofactorRows = 0;
  let liftRows = 0;
  let rowOneColumns = 0;
  let firstTwo = 0;
  let allLow = 0;
  for (let two = 4; two <= limit; two *= 2) {
    for (let u = 1; two * u <= limit && 3 * u ** 3 < two; u += 2) {
      const n = two * u;
      if (n < 8) continue;
      const parts = [0, 1, 2].map((t) => components(n - t));
      const { cofactorPass, liftPass } = rowBound(n, u, parts);
      if (cofactorPass) cofactorRows++;
      if (liftPass) liftRows++;
      const candidates = [...rowOne(n, parts[1])];
      rows++;
      if (n <= 500) {
        const direct = [];
        for (let j = 4; 2 * j <= n; j++) if (parts[1].every(({ power }) => j % power <= 1)) direct.push(j);
        assert.deepEqual(candidates.slice().sort((a, b) => a - b), direct);
      }
      for (const j of candidates) {
        rowOneColumns++;
        if (!parts[0].every(({ power }) => j % power === 0)) continue;
        firstTwo++;
        if (!parts[2].every(({ power }) => j % power <= 2)) continue;
        allLow++;
        const full = parts.every((row) => row.every(({ p }) => digitsPass(n, j, p)));
        assert.ok(!full, `Bad row found: n=${n}, j=${j}`);
      }
    }
  }
  console.log(`Exact cubic replay through ${limit}: ${rows} rows, ${rowOneColumns} row-one columns, ${firstTwo} also row zero, ${allLow} all low labels`);
  console.log(`Row-only restriction through ${limit}: ${cofactorRows} pass with unit lifted mass, ${liftRows} pass with the actual row-zero and row-one lifts`);
}

function checkGroupControls() {
  const candidates = [];
  for (const B of [3, 5, 7]) {
    for (const lambda of [1, 3]) {
      if (lambda === 3 && B % 3 === 0) continue;
      for (let r = 1; 2 * r < lambda * B; r++) {
        if (r % B === 0 || (lambda === 3 && r % 3 === 0)) continue;
        let odd = r;
        let power = 0;
        while (odd % 2 === 0) {
          odd /= 2;
          power++;
        }
        if (power % 2 === 0 && (odd + lambda * B) % 8 === 0) {
          candidates.push({ B, lambda, r });
        }
      }
    }
  }
  assert.deepEqual(candidates, [{ B: 5, lambda: 3, r: 1 }, { B: 5, lambda: 3, r: 4 },
    { B: 7, lambda: 1, r: 1 }]);
  const residues7 = new Set([1, 2, 4]);
  assert.ok([...residues7].every((r) => 3 * r % 7 !== 1));
  assert.equal(2n ** 147n % 343n, 1n);
  assert.notEqual(2n ** 49n % 343n, 1n);
  assert.notEqual(2n ** 21n % 343n, 1n);
  assert.equal(5 * 16 ** 2 + 6 * 16 - 4, 7 * 14 ** 2);
  assert.ok(243n ** 5n < 30_000_000n * 8n ** 5n);

  for (const [n, j, t] of [[20480, 5, 0], [32, 6, 2]]) {
    assert.ok(digitsPass(n, j, 5));
    assert.equal((n - t) / 5 % 5, 1);
    assert.equal(j % 5, t / 2);
    const shifted = (j - t / 2) * (n - j - t / 2);
    assert.equal(shifted % 125, 0);
    assert.notEqual(shifted % 625, 0);
  }
  console.log("Small middle groups, dyadic period and two quotient-lift controls checked");
}

function checkRowOneLifts() {
  for (const [n, p, component, columns] of [
    [56, 5, 5, [5, 6, 25, 26]],
    [64, 3, 9, [9, 10, 27, 28]],
  ]) {
    assert.ok(components(n - 1).some(({ power }) => power === component));
    const quotient = (n - 1) / component;
    assert.equal((quotient - 1) % p, 0);
    assert.notEqual((quotient - 1) % (p * p), 0);
    for (const [index, j] of columns.entries()) {
      assert.equal(j % component, index % 2);
      assert.ok(digitsPass(n, j, p));
      const k = n - j;
      const products = [j * k, (j - 1) * (k - 1)];
      const liftedSide = [1, 0, 0, 1][index];
      for (const [side, product] of products.entries()) {
        const modulus = side === liftedSide ? p * component : component;
        assert.equal(product % modulus, 0);
        assert.notEqual(product % (p * modulus), 0);
      }
    }
  }
  assert.ok(81 * 16 ** 4 < 128 * 15 ** 4);
  assert.ok(128 * 255 ** 3 > 126 * 256 ** 3);
  console.log("Eight row-one controls checked across both lift destinations, including active p=3");
}

function checkSquareSplits() {
  for (const [root, column, U, V, oddCofactor] of [
    [4, 5, 5, 1, 1],
    [4, 6, 3, 5, 1],
    [384, 33705, 35, 4213, 9],
  ]) {
    const X = BigInt(root);
    const j = BigInt(column);
    const n = X * X;
    const M = (n - 2n) / 2n;
    assert.equal(column % U, 0);
    assert.equal((column - 1) % V, 0);
    for (const sign of [-1, 1]) {
      const first = root + sign;
      const second = root - sign;
      const gamma = BigInt(first / gcd(first, U) * (second / gcd(second, V)));
      const signedTerm = BigInt(sign) * gamma * X;
      const numerator = 2n * gamma * j - gamma - signedTerm;
      assert.equal(numerator % (n - 1n), 0n);
      const z = numerator / (n - 1n) - gamma;
      const remainder = z * (z * z + 2n * gamma * gamma) +
        signedTerm * (3n * z * z - 2n * gamma * gamma);
      const consecutive = (2n * gamma) ** 3n * j * (j - 1n) * (j - 2n);
      assert.equal((consecutive - remainder) % M, 0n);
      assert.equal(remainder % BigInt(oddCofactor), 0n);
    }
  }
  for (const [X, B, s] of [[16, 5, 2], [56, 3, 116]]) {
    const Bminus = gcd(B, X - 1);
    const Bplus = gcd(B, X + 1);
    const Aminus = (X - 1) / Bminus;
    const Aplus = (X + 1) / Bplus;
    const A = Aminus * Aplus;
    assert.equal((B * B * s + 1) % A, 0);
    assert.ok(2 * B * s < A);
    assert.equal((4 * s * Bplus ** 2 + Aminus ** 2) % Aplus, 0);
    assert.equal((4 * s * Bminus ** 2 + Aplus ** 2) % Aminus, 0);
    assert.ok(B * B < 3 * X + 6);
  }
  console.log("Square-row remainders and twice-square middle split checked on signed controls");
}

function twoOrder(value) {
  let order = 0;
  while (value % 2n === 0n) {
    value /= 2n;
    order++;
  }
  return order;
}

function checkPositiveCubicProduct() {
  let columns = 0;
  let lowOrder = 0;
  let highOrder = 0;
  let lowShifted = 0;
  let highShifted = 0;
  for (let row = 16; row <= 256; row += 8) {
    const n = BigInt(row);
    const h = twoOrder(n);
    const rowOne = components(row - 1);
    const rowTwo = components(row - 2);
    if ((row - 2) % 3 === 0 && (row - 2) % 9 !== 0) rowTwo.push({ p: 3, power: 3 });
    for (let column = 4; 2 * column < row; column++) {
      const j = BigInt(column);
      const H = j * (n - j);
      const H1 = (j - 1n) * (n - j - 1n);
      const D = n - 2n * j;
      const Q = 4n * H * H - 2n * n * (n - 1n) * H + n * (n - 1n) ** 2n * (n - 2n);
      const P = n * n * H * (n - 2n) * Q;
      const K = 2n * H1 + n * (n - 1n);
      const P1 = n * n * H1 * (n - 2n) * K * K;
      assert.equal(Q, n * (n - 2n) * ((n - 1n) ** 2n - H) - H * D * D);
      assert.equal(4n * Q, D ** 4n - 2n * n * D * D + n * (n - 2n) ** 2n * (3n * n - 2n));
      assert.ok(0n < Q && Q < n * (n - 1n) ** 2n * (n - 2n));
      assert.ok(0n < K && 2n * K < 3n * n * n);
      for (const [parts, label] of [[rowOne, 1], [rowTwo, 2]]) {
        for (const { power } of parts) {
          if (column % power <= label) {
            const cube = BigInt(power) ** 3n;
            assert.equal(P % cube, 0n);
            assert.equal(P1 % cube, 0n);
          }
        }
      }
      const t = twoOrder(j);
      if (t < h) {
        if (4 * t + 2 < h + 1) {
          assert.equal(twoOrder(P), 2 * h + 6 * t + 3);
          lowOrder++;
        } else {
          assert.ok(twoOrder(P) >= 3 * h + 2 * t + 2);
          highOrder++;
        }
      }
      const s = twoOrder(H1);
      if (s + 1 < h) {
        assert.equal(twoOrder(P1), 2 * h + 3 * s + 3);
        lowShifted++;
      } else {
        assert.ok(twoOrder(P1) >= 4 * h + s + 1);
        highShifted++;
      }
      columns++;
    }
  }
  assert.ok(lowOrder > 0 && highOrder > 0);
  assert.ok(lowShifted > 0 && highShifted > 0);
  assert.ok(27 * 256 ** 2 < 28 * 255 * 254);
  assert.ok(9 * 27 * 256 ** 3 < 256 * 255 ** 3);
  console.log(`Two positive cubic products checked on ${columns} columns, with ${lowOrder + lowShifted} exact and ${highOrder + highShifted} lower two-adic orders`);
}

function checkThresholdIdentities() {
  // Polynomial identities in independent n,H. The degrees are at most 6 in n
  // and 3 in H, so agreement on a 10 by 10 grid proves them.
  let points = 0;
  for (let a = 0n; a < 10n; a++) {
    for (let H = 0n; H < 10n; H++) {
      const n = a - 3n;
      const Q = 4n * H * H - 2n * n * (n - 1n) * H + n * (n - 1n) ** 2n * (n - 2n);
      const H1 = H - (n - 1n);
      // Integer N of the threshold lead times 4 G^2 Q_1^3 M^2.
      assert.equal(Q * ((n - 1n) * (n - 2n) + 2n * H) - n * (n - 1n) ** 3n * (n - 2n) ** 2n, 8n * H * H * H1);
      // K/(2 Q_1 A) = G r_0 + lambda B, so T w_1 = lambda B + G r_0.
      assert.equal(2n * H1 + n * (n - 1n), 2n * H + (n - 1n) * (n - 2n));
      points++;
    }
  }
  console.log(`Threshold identities N=2H^2H_1/(G^2Q_1^3M^2) and Tw_1=lambda B+Gr_0 checked on ${points} grid points`);
}

const outerPrimes = {
  "3,1,1,1": [673, 5], "3,1,2,1": [7],
  "5,1,1,1": [11], "5,1,1,3": [3], "5,1,2,1": [41], "5,1,2,3": [11],
  "5,1,3,1": [11], "5,1,3,3": [11], "5,1,4,1": [11], "5,1,4,3": [3],
  "5,3,7,7": [11], "5,3,11,11": [13], "5,3,13,13": [31], "5,3,14,7": [11],
  "7,1,2,1": [127], "7,1,3,1": [127], "7,1,4,1": [113, 1429],
  "7,1,5,1": [673, 257, 1249, 2029, 131, 911, 71], "7,1,5,15": [337],
  "7,1,6,1": [337], "7,3,2,1": [43], "7,3,5,1": [337], "7,3,8,1": [43],
  "7,3,11,1": [337], "7,3,17,1": [127], "7,3,20,1": [43],
  "9,1,1,1": [17, 37], "9,1,2,1": [73], "9,1,4,1": [73], "9,1,5,1": [109],
  "9,1,5,5": [7], "9,1,7,1": [37], "9,1,7,7": [31], "9,1,8,1": [73],
};
const middlePrimes = {
  "11,1,5,1": [89], "11,1,5,3": [3], "13,1,3,1": [53], "13,1,3,3": [79],
  "15,1,4,1": [7], "17,1,7,1": [919, 631, 11, 409],
  "19,1,5,1": [571], "19,1,5,3": [7],
};

function periodTest(size, lambda, k, u, middle, primes) {
  const modulus = size ** (middle ? 3 : 2);
  let period = order(modulus);
  if (lambda === 3) period = period * 6 / gcd(period, 6);
  const target = mod(1 + lambda * size * inverse(k % modulus, modulus), modulus);
  let residues = Array.from({ length: period }, (_, h) => h).filter((h) =>
    u * powerMod(2, mod(h - 1, period), modulus) % modulus === target &&
    (lambda !== 3 || u * powerMod(2, h, 9) % 9 === mod(1 + 3 * size * inverse(k % 9, 9), 9)));
  const nonemptyInitially = residues.length > 0;
  for (const p of primes) {
    assert.ok(lambda * size % p !== 0);
    for (let d = 2; d * d <= p; d++) assert.notEqual(p % d, 0);
    const newPeriod = period * order(p) / gcd(period, order(p));
    const squares = new Set(Array.from({ length: p }, (_, x) => x * x % p));
    const reciprocal = inverse(lambda * size % p, p);
    const lifted = [];
    for (const a of residues) {
      for (let h = a; h < newPeriod; h += period) {
        const n = u * powerMod(2, h, p) % p;
        const term = k * reciprocal * (n - 1) * (n - 2);
        const square = middle ? n * n - 2 * term : 1 + 4 * term;
        if (squares.has(mod(square, p))) lifted.push(h);
      }
    }
    period = newPeriod;
    residues = lifted;
  }
  return { nonemptyInitially, residues, period };
}

function checkPeriodicGroups() {
  const outerLeft = [];
  const outerRight = [];
  const middleSurvivors = [];
  for (const middle of [false, true]) {
    const sizes = middle ? [3, 5, 7, 9, 11, 13, 15, 17, 19, 21] : [3, 5, 7, 9];
    for (const size of sizes) {
      for (const lambda of [1, 3]) {
        if (gcd(size, lambda) > 1) continue;
        for (let k = 1; k < lambda * size; k++) {
          if (gcd(k, lambda * size) > 1) continue;
          if (middle) {
            if (2 * k >= lambda * size) continue;
            let odd = k;
            let e = 0;
            for (; odd % 2 === 0; odd /= 2) e++;
            if (e % 2 || (odd + lambda * size) % 8) continue;
          }
          const us = new Set();
          for (let v = 1; v <= k; v += 2) {
            if (k % (middle ? v * v : v) !== 0) continue;
            us.add(v);
            if (lambda === 1 && v % 3 !== 0) us.add(3 * v);
          }
          for (const u of us) {
            if ((lambda === 3 || size % 3 === 0) && u % 3 === 0) continue;
            const key = [size, lambda, k, u].join();
            const primes = (middle ? middlePrimes : outerPrimes)[key] ?? [];
            const { nonemptyInitially, residues, period } = periodTest(size, lambda, k, u, middle, primes);
            if (primes.length) assert.ok(nonemptyInitially && residues.length === 0, key);
            if (!residues.length) continue;
            const survivor = [size, lambda, k, u, period, ...residues];
            if (middle) middleSurvivors.push(survivor);
            else if (4 * k > lambda * size) outerLeft.push(survivor);
            else outerRight.push(survivor);
          }
        }
      }
    }
  }
  assert.deepEqual(outerLeft, []);
  assert.deepEqual(outerRight, [[7, 1, 1, 1, 21, 4]]);
  assert.deepEqual(middleSurvivors, [[7, 1, 1, 1, 147, 4], [15, 1, 1, 1, 900, 5]]);
  console.log("Periodic cubic sieve: one small outer branch and two small middle branches survive");
}

function checkDyadicOuterAllocations() {
  // The chosen factor is Z - side, where side = -1 for a and +1 for b.
  const certificates = [
    [1, -1, -1, 12, [61681, 7, 54001]],
    [1, -1, 1, 18, [11]],
    [1, 1, -1, 2, [17, 61, 97, 73, 1153, 3457, 769, 15361, 541, 163, 1621, 1459]],
    [1, 1, 1, 8, [151]],
    [3, -1, -1, 4, [11]],
    [3, -1, 1, 6, [11]],
    [3, 1, -1, 14, [17]],
    [3, 1, 1, 16, [11]],
    [7, -1, -1, 16, [11]],
    [7, -1, 1, 14, [17]],
    [7, 1, -1, 6, [17]],
    [7, 1, 1, 4, [11]],
    [9, -1, -1, 8, [11]],
    [9, -1, 1, 2, [61, 241, 97, 193, 26881, 769, 6337, 18433, 271, 1621, 2917, 87481]],
    [9, 1, -1, 18, [11]],
    [9, 1, 1, 12, [11]],
  ];
  assert.equal(order(25), 20);
  assert.equal(new Set(certificates.map(([t, sign, side]) => [t, sign, side].join())).size, 16);
  const survivors = [];
  for (const [t, sign, side, expectedStart, primes] of certificates) {
    let period = 20;
    let residues = Array.from({ length: period }, (_, h) => h).filter((h) => {
      const z = sign * powerMod(2, h, 25);
      return mod(t * (z - side) - 5, 25) === 0;
    });
    assert.deepEqual(residues, [expectedStart]);
    for (const p of primes) {
      assert.ok(p > 2 && p % 5 !== 0);
      for (let d = 2; d * d <= p; d++) assert.notEqual(p % d, 0);
      const orderAtPrime = order(p);
      const newPeriod = period * orderAtPrime / gcd(period, orderAtPrime);
      const inverseFive = inverse(5, p);
      const lifted = [];
      for (const start of residues) {
        for (let h = start; h < newPeriod; h += period) {
          const z = mod(sign * powerMod(2, h % orderAtPrime, p), p);
          const square = z * z % p;
          const factor = mod(t * (square - 1) - 5 * z + 5, p);
          const numerator = mod((2 * square - 1) * factor, p);
          const value = mod(1 + 4 * numerator * inverseFive, p);
          if (value === 0 || powerMod(value, (p - 1) / 2, p) === 1) lifted.push(h);
        }
      }
      period = newPeriod;
      residues = lifted;
    }
    if (residues.length) survivors.push([t, sign, side, period, ...residues]);
  }
  assert.deepEqual(survivors, [[1, 1, -1, 311040, 2], [9, -1, 1, 933120, 2]]);
  console.log("Dyadic outer-allocation sieve at m=5: 14 of 16 branches excluded at every height");

  for (const [t, sign, period, constant, witnessDivisors, cycleSize] of [
    [1, 1, 311040, 993, [1, 3, 9], 4],
    [9, -1, 933120, 2977, [1, 3, 5, 15], 18],
  ]) {
    const z = -4 * sign;
    assert.equal(5 + 4 * (2 * z ** 2 - 1) * (t * (z ** 2 - 1) - 5 * z + 5), 5 * constant);
    assert.equal(constant % 4, 1);
    let oddPart = period;
    let firstOrder = 0;
    while (oddPart % 2 === 0) {
      oddPart /= 2;
      firstOrder++;
    }
    assert.ok(firstOrder >= 2 && witnessDivisors.every((d) => oddPart % d === 0));
    const orderAtConstant = order(constant);
    const seen = new Set();
    let exponent = powerMod(2, firstOrder, orderAtConstant);
    while (!seen.has(exponent)) {
      seen.add(exponent);
      assert.ok(witnessDivisors.some((d) =>
        jacobi(1 + powerMod(2, exponent * d % orderAtConstant, constant), constant) === -1));
      exponent = 2 * exponent % orderAtConstant;
    }
    assert.equal(seen.size, cycleSize);
  }
  console.log("Jacobi-symbol cycles exclude both remaining m=5 branches at every height");
}

const limit = Number(process.argv[2] ?? "30000000");
assert.ok(Number.isInteger(limit) && 64 <= limit && limit <= 1_000_000_000);
checkGroupControls();
checkRowOneLifts();
checkSquareSplits();
checkPositiveCubicProduct();
checkThresholdIdentities();
checkPeriodicGroups();
checkDyadicOuterAllocations();
replay(limit);
