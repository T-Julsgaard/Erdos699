export function mod(a, modulus) {
  return (a % modulus + modulus) % modulus;
}

export function gcd(a, b) {
  while (b !== 0) [a, b] = [b, a % b];
  return a;
}

export function inverse(a, modulus) {
  let remainder = modulus;
  let previous = 0;
  let next = 1;
  while (a !== 0) {
    const quotient = Math.floor(remainder / a);
    [remainder, a] = [a, remainder % a];
    [previous, next] = [next, previous - quotient * next];
  }
  if (remainder !== 1) throw new RangeError("Modular inverse requires coprime inputs");
  return mod(previous, modulus);
}

export function jacobi(a, modulus) {
  a = mod(a, modulus);
  let sign = 1;
  while (a !== 0) {
    while (a % 2 === 0) {
      a /= 2;
      if (modulus % 8 === 3 || modulus % 8 === 5) sign = -sign;
    }
    [a, modulus] = [modulus, a];
    if (a % 4 === 3 && modulus % 4 === 3) sign = -sign;
    a %= modulus;
  }
  return modulus === 1 ? sign : 0;
}

// Use Number only when every product in repeated squaring is exactly representable.
export function powerMod(a, exponent, modulus) {
  if (modulus > Math.floor(Math.sqrt(Number.MAX_SAFE_INTEGER))) {
    let value = 1n;
    const divisor = BigInt(modulus);
    let base = BigInt(a) % divisor;
    for (let e = BigInt(exponent); e > 0n; e >>= 1n) {
      if (e % 2n) value = value * base % divisor;
      base = base * base % divisor;
    }
    return Number(value);
  }
  let value = 1;
  a %= modulus;
  for (let e = exponent; e > 0; e = Math.floor(e / 2)) {
    if (e % 2) value = value * a % modulus;
    a = a * a % modulus;
  }
  return value;
}

export function orderOfTwo(modulus) {
  let residue = 2 % modulus;
  let exponent = 1;
  while (residue !== 1) {
    residue = 2 * residue % modulus;
    exponent++;
  }
  return exponent;
}
