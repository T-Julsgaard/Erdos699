"""Replay the exact elimination for a balanced sextic with linear V - U."""

import sympy as sp


def eliminate():
    y, z, lam, a, b = sp.symbols("y z lam a b")
    w = a * y**3 + b * y**2 - 3 * z * y + 1
    factors = [((z - r)**2 - 1) * y**2 + 2 * lam * (z - r) * y + lam * (lam - 1)
               for r in (-2, 0, 2)]
    identity = sp.Poly(sp.prod(factors) + lam**3 * (lam - 1)**2 * (w**2 - y**2 - lam), y)
    assert identity.nth(0) == 0 and identity.nth(1) == 0

    scale = 2 * lam**3 * (lam - 1)**2
    second = identity.nth(2)
    assert sp.expand(second.coeff(b) - scale) == 0
    b_value = sp.cancel(-second.subs(b, 0) / scale)
    assert sp.denom(sp.cancel(b_value * 2 * lam * (lam - 1))) == 1

    third = identity.nth(3)
    assert sp.expand(third.coeff(a) - scale) == 0
    a_value = sp.cancel(-third.subs({a: 0, b: b_value}) / scale)
    assert sp.denom(sp.cancel(a_value * 2 * lam * (lam - 1)**2)) == 1

    equations = [sp.numer(sp.cancel(identity.nth(exponent).subs({a: a_value, b: b_value})))
                 for exponent in (4, 5, 6)]
    basis = sp.groebner(equations, lam, z, domain=sp.QQ)
    _, remainder = basis.reduce(lam * (z**2 - 1))
    assert remainder == 0
    print("Linear difference: the coefficient ideal forces lam*(z^2 - 1) = 0.")


if __name__ == "__main__":
    eliminate()
