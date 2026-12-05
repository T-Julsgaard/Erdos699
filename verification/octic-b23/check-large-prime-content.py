"""Check the large-prime content criterion and three coefficient-seed obstructions."""

from fractions import Fraction
from itertools import product
from math import comb, gcd, isqrt
from pathlib import Path
from runpy import run_path

from flint import arb, ctx


def check_large_primes():
    limit = 18
    primes = [p for p in range(2, 3 * limit + 2)
              if all(p % q for q in range(2, isqrt(p) + 1))]
    checks = 0
    for A, B, C in product(range(limit + 1), repeat=3):
        N = A + B + C + 1
        content = gcd(*(comb(A + C - r, C) * comb(B + r, r) for r in range(A + 1)))
        for p in primes:
            if not N < p * p:
                continue
            indicator = A % p + B % p + C % p >= 2 * p - 1
            assert (content % p == 0) == indicator and content % (p * p) != 0
            checks += 1
    print(f"{checks} exact large-prime checks for 0 <= A, B, C <= {limit}.")


def omega_upper(shape, content_upper):
    # Seed 225 - 2*112 = 1. The peak is the positive critical point of
    # u^y (1-u)^z (1-(224/225)u)^x.
    c, d, e = shape
    x, y, z = e, c - d, d
    total = x + y + z
    ratio = arb(224) / 225
    slope = y * (1 + ratio) + z + x * ratio
    u = 2 * y / (slope + (slope * slope - 4 * ratio * total * y).sqrt())
    assert 0 < u and u < 1
    log_peak = y * u.log() + z * (1 - u).log() + x * (1 - ratio * u).log()
    entropy = total * arb(total).log() - sum(v * arb(v).log() for v in (x, y, z))
    upper = arb(content_upper.numerator) / content_upper.denominator
    return y * arb(225).log() - c * arb(2).log() - entropy - log_peak + upper


def check_seed_shapes():
    ctx.prec = 384
    root = Path(__file__).resolve().parents[1]
    content = run_path(str(root / "octic-b12" / "content-certificate.py"))
    terms = 1000
    for shape, limit in (((50, 37, 37), -159), ((180, 133, 132), -621), ((180, 133, 133), -443)):
        upper = content["rate"](shape, terms) + Fraction(shape[0] + shape[2], terms + 1)
        omega = omega_upper(shape, upper)
        assert 100 * omega < limit
        print(f"{shape}: content upper bound about {float(upper):.6f}, Omega upper bound {omega.str(12)}.")


if __name__ == "__main__":
    check_large_primes()
    check_seed_shapes()
