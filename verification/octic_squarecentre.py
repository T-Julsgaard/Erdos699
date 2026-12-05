"""Directed endpoint arithmetic for the octic square-centre Padé alternatives."""

from dataclasses import dataclass
from fractions import Fraction
from math import comb, factorial, floor

from flint import arb


PRIMES = (2, 3, 5, 7)


def ball(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def factor(value):
    powers = {}
    for prime in PRIMES:
        while value % prime == 0:
            value //= prime
            powers[prime] = powers.get(prime, 0) + 1
    return powers if value == 1 else None


def content_premise(c, d, e):
    total = c + e
    parts = (e, c - d, d)
    rate = Fraction(0)
    for t in range(1, 30 * total + 1):
        quotients = [divmod(part * t, total) for part in parts]
        if sum(q for q, _ in quotients) == t - 2 and all(r for _, r in quotients):
            term = Fraction(total, t) - max(Fraction(v, q + 1) for v, (q, _) in zip(parts, quotients))
            rate += max(term, 0)
    return Fraction(floor(rate * 1000), 1000) * Fraction(49, 50)


def beta_block(a, b, c, r):
    return sum(Fraction(comb(c, j) * factorial(a) * factorial(b + j), factorial(a + b + j + 1))
               * (1 - r) ** (c - j) * r ** j for j in range(c + 1))


@dataclass(frozen=True)
class Endpoint:
    omega: arb
    z: arb
    log_kappa: arb
    log_large_bound: arb
    slopes: dict

    def losses(self, prime):
        slope = self.slopes[prime]
        return 1 - 2 * slope / self.z, (slope * (1 - self.log_kappa / self.z)).max(arb(0))

    def target_margins(self, prime, ordinary, start, height_log):
        tau, loss = self.losses(prime)
        target = ball(Fraction(ordinary, 10000))
        return ((tau - target) * height_log - loss - arb(2).log(),
                (1 - target) * height_log - self.slopes[prime] * (start + 1) - arb(2).log())


def endpoint(p_seed, q_seed, shape, content):
    left, right = factor(p_seed), factor(q_seed)
    assert p_seed - q_seed == 1 and left and right
    c, d, e = shape
    assert c > d > 0 and e > 0
    total, h = c + e, c + e - d
    x, y, z = e, c - d, d
    eta = Fraction(1, p_seed)
    entropy = total * arb(total).log() - sum(t * arb(t).log() for t in (x, y, z))

    def mode(a, b, ratio):
        r = ball(ratio)
        coefficient = a * (1 + r) + z + b * r
        peak = 2 * a / (coefficient + (coefficient**2 - 4 * r * total * a).sqrt())
        assert 0 < peak and peak < 1
        return peak**a * (1 - peak)**z * (1 - r * peak)**b

    qb, eb = mode(y, x, 1 - eta), mode(x, y, eta)
    leading = ball(Fraction(total, x * y * z)).sqrt() * ball(Fraction(1, 12 * total)).exp() / (2 * arb.pi())
    kb, ke = [], []
    for shift in (0, 1):
        coefficient = ball(y if shift == 0 else Fraction(x * z, total))
        kb.append(coefficient * leading * ball(beta_block(y + shift - 1, z - shift, x - shift, 1 - eta))
                  / qb / p_seed**shift)
        ke.append(coefficient * leading * ball(beta_block(x - shift, z - shift, y + shift - 1, eta))
                  / eb * arb(p_seed)**(shift - 1))
    omega = (h - e) * arb(p_seed).log() - entropy - qb.log() + ball(content)
    z_bound = c * arb(q_seed).log() + (h - y) * arb(p_seed).log() - entropy - eb.log() + ball(content)
    slopes = {prime: (h if prime in left else c) * power * arb(prime).log()
              for prime, power in (left | right).items()}
    return Endpoint(omega, z_bound, -(4 * ke[0].max(ke[1])).log(),
                    (20000 * kb[0].max(kb[1])).log(), slopes)
