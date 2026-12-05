import assert from "node:assert/strict";

const values = Array.from({ length: 10 }, (_, index) => BigInt(index - 4));

for (const b of values) {
  for (const c of values) {
    for (const s of values) {
      const u = b + s;
      const r1 = 2n * b + s - 1n;
      const r0 = b * b - 2n * c + (2n * b - 1n) * s + s * s;
      const pAtS = s * u * u - (s + c) ** 2n;
      assert.equal(pAtS - u * (c * c - r1 * c + r0), (c - b) * (u * u - c * (u + 1n) - s));

      const quotientConstant = -2n * s - 4n - r1;
      assert.equal(s * s - 8n * c - r0 - quotientConstant * r1, 3n * u * u + 4n * u - 3n * s - 6n * c - 3n);
    }
  }
}

function clearedConstant(u, s) {
  return 9n * s * s + (-18n * u * u - 12n * u + 9n) * s
    + 9n * u ** 4n + 24n * u ** 3n + 22n * u * u - 6n * u - 18n;
}

for (const u of values) {
  for (const s of values) {
    const b = u - s;
    const sixC = 3n * u * u + 4n * u - 3n * s - 3n;
    const sixR0 = 6n * (b * b + (2n * b - 1n) * s + s * s) - 2n * sixC;
    const quotientConstant = -3n * s - 2n * b - 3n;
    assert.equal(-4n * sixC * sixC - 6n * quotientConstant * sixR0, -4n * clearedConstant(u, s));
  }

  const numerator = 3n * u ** 3n + u * u + u - 3n;
  const denominator = 3n * (u - 1n);
  const substitution = 9n * numerator * numerator + (-18n * u * u - 12n * u + 9n) * numerator * denominator
    + clearedConstant(u, 0n) * denominator * denominator;
  assert.equal(substitution, 9n * u * u * (4n * u - 3n) * (3n * u * u + 4n * u - 3n));
}

// Every checked identity has degree at most six in each input variable.
console.log("Centred sextic: both remainder identities and the univariate factorization hold exactly.");
