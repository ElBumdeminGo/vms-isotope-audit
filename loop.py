"""Two routes through the VMS binding-energy sensitivities. Python 3.9+.

Run directly for an exact sign check, a rational enclosure of the loop,
and independent numerical line integrals. Only the standard library is used.
"""

from fractions import Fraction as F
from math import fsum
from typing import NamedTuple


class Coefficients(NamedTuple):
    """Effective coefficients K b_i in MeV. Defaults transcribe PMA §6.4."""
    v: F = F("15.8")
    s: F = F("18.3")
    q: F = F(23)
    c: F = F("0.71")


DEFAULT = Coefficients()


def binding(a, z, k=DEFAULT):
    """Part D with zero micro-correction. Evaluated numerically."""
    n = a - z
    t = a ** (1 / 3)
    return k.v*a - k.s*t*t - k.q*(n-z)**2/a - k.c*z*z/t


def printed(a, z, k=DEFAULT):
    """Part E, in order d/dA then d/dZ, as printed on PDF page 19."""
    n = a - z
    t = a ** (1 / 3)
    p = k.v - 2*k.s/(3*t) + k.q*(n-z)**2/a**2 + k.c*z*z/(3*a*t)
    r = -2*k.q*(n-z)/a - 2*k.c*z/t
    return p, r


def corrected(a, z, k=DEFAULT):
    """Differentiate part D after expanding -(A-2Z)^2/A."""
    t = a ** (1 / 3)
    p = k.v - 2*k.s/(3*t) - k.q + 4*k.q*z*z/a**2 + k.c*z*z/(3*a*t)
    r = 4*k.q - 8*k.q*z/a - 2*k.c*z/t
    return p, r


def step_64(k=DEFAULT):
    """Exact Fe-64 to Co-64 changes. Volume and surface cancel at fixed A."""
    def value(z):
        return -k.q*(64-2*z)**2/64 - k.c*z*z/4

    def slope(z):
        return -2*k.q*(64-2*z)/64 - 2*k.c*z/4

    # Trapezoid is exact for an affine function on a unit interval.
    return value(27)-value(26), (slope(26)+slope(27))/2


def circulation_bounds(a=64, z=26, q=F(23), terms=12):
    """Rational bounds for the counterclockwise unit square at (a,z).

    log(1+1/a) = 2 atanh(1/(2a+1)). Bound the omitted positive terms
    by replacing every remaining denominator with its smallest value.
    """
    if a < 1 or terms < 1 or q < 0:
        raise ValueError("Require positive A and term count, nonnegative q")
    x = F(1, 2*a+1)
    series = 2*sum(x**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    offset = F(3*(2*z+1), 2*a*(a+1))
    return 4*q*(series-offset), 4*q*(series+tail-offset)


def integrate(f, start, stop, panels=128):
    """Composite Simpson rule, independent of the closed-form loop."""
    if panels <= 0 or panels % 2:
        raise ValueError("Use a positive even number of panels")
    h = (stop-start)/panels
    interior = fsum((4 if i % 2 else 2)*f(start+i*h) for i in range(1, panels))
    return h*(f(start)+interior+f(stop))/3


def edges(field, a=64, z=26):
    """Oriented bottom, right, top, left edges in (A,Z) coordinates."""
    return (
        integrate(lambda u: field(u, z)[0], a, a+1),
        integrate(lambda v: field(a+1, v)[1], z, z+1),
        integrate(lambda u: field(u, z+1)[0], a+1, a),
        integrate(lambda v: field(a, v)[1], z+1, z),
    )


def two_cells():
    """Certify the sharp minimax edge correction for [64,65] x [26,28].

    The outer six edges sum to L0+L1. Subtract r=(L0+L1)/6 on each
    perimeter edge in CCW orientation. Subtract (L0-L1)/2 on the shared
    edge in the lower cell's CCW orientation. Both corrected loops close.
    """
    l0, h0 = circulation_bounds()
    l1, h1 = circulation_bounds(z=27)
    # Both bounds use the same log series, so the log cancels exactly.
    if not (l0-l1 == h0-h1 == F(12*23, 64*65)):
        raise ArithmeticError("Unexpected difference between adjacent loops")
    shared = (l0-l1)/2
    lower, upper = -(h0+h1)/6, -(l0+l1)/6
    if not (0 < shared < lower < upper):
        raise ArithmeticError("Shared edge would exceed perimeter bound")
    return lower, upper, shared


def main():
    direct, across = step_64()
    if (direct, across) != (F("6.405"), F("-17.31375")):
        raise ArithmeticError("Unexpected isobar step")
    print(f"A=64, Z=26 to 27: D {float(direct):+.5f}, E {float(across):+.5f} MeV")
    lo, hi = circulation_bounds()
    if not (lo < hi < 0 and hi-lo < F(1, 10**45)):
        raise ArithmeticError("Loop enclosure failed")
    # Print outward-rounded decimal endpoints using integer arithmetic.
    scale = 10**15
    left, right = lo*scale // 1, -((-hi*scale) // 1)
    print(f"Exact bound: {left} < loop * 10^15 < {right} (MeV)")
    print(f"One cell, minimum worst edge correction: {float(-hi/4):.12f} MeV")
    lower, _, shared = two_cells()
    print(f"Two cells, minimum worst edge correction: {float(lower):.12f} MeV")
    print(f"Shared edge correction, lower CCW orientation: {shared} MeV")
    print(f"Direct binding change, (64,26) to (65,27): {binding(65,27)-binding(64,26):+.9f} MeV")
    for field, target in [(printed, float(lo)), (corrected, 0.0)]:
        changes = edges(field)
        first, second = fsum(changes[:2]), -fsum(changes[2:])
        if abs(first-second-target) > 1e-10:
            raise ArithmeticError("Numerical integration disagrees with the proof")
        print(f"{field.__name__:9s} A then Z {first:+.9f}, Z then A {second:+.9f}, "
              f"loop {fsum(changes):+.9f} MeV")


if __name__ == "__main__":
    main()
