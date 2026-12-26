"""Exact checks for the fixed-Z route in Particle Mechanics §11.2.2 D–F.

Run with Python 3.8+. No packages, network access or floating-point arithmetic.
The formulas below are transcribed by hand. This checks their consequences.
"""

from collections import defaultdict
from fractions import Fraction as F
from math import prod


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


class Polynomial(dict):
    """Laurent polynomials keyed by exponents of (t, Z, V, S, Q, C).

    t = A^(1/3) > 0. V, S, Q, C denote the four effective coefficients
    K b_V, K b_S, K b_A, K b_C. Q names the asymmetry coefficient.
    """

    def __add__(self, other):
        result = Polynomial(self)
        for term, value in other.items():
            result[term] = result.get(term, 0) + value
            if not result[term]:
                del result[term]
        return result

    def __sub__(self, other):
        return self + (-1) * other

    def __rmul__(self, scalar):
        return Polynomial({m: scalar * v for m, v in self.items() if scalar * v})

    def __mul__(self, other):
        result = defaultdict(F)
        for a, x in self.items():
            for b, y in other.items():
                result[tuple(i + j for i, j in zip(a, b))] += x * y
        return Polynomial({m: v for m, v in result.items() if v})

    def dA(self):
        # At fixed Z and coefficients, d(t^n)/dA = (n/3) t^(n-3).
        return Polynomial({(n - 3, *rest): F(n, 3) * v
                           for (n, *rest), v in self.items() if n})

    def at(self, t, z, v, s, q, c):
        point = tuple(map(F, (t, z, v, s, q, c)))
        return sum(coeff * prod(x**p for x, p in zip(point, powers))
                   for powers, coeff in self.items())


def t(n):
    return Polynomial({(n, 0, 0, 0, 0, 0): F(1)})


def verify():
    Z, V, S, Q, C = (Polynomial({tuple(int(i == j) for i in range(6)): F(1)})
                     for j in range(1, 6))
    A = t(3)
    N = A - Z
    D = N - Z
    x = D * t(-3)

    # §D binding and §E printed slope, with the default micro term zero.
    B = V * A - S * t(2) - Q * D * D * t(-3) - C * Z * Z * t(-1)
    P = V - F(2, 3) * S * t(-1) + Q * x * x + F(1, 3) * C * Z * Z * t(-4)
    slope = B.dA()
    require(P - slope == 2 * Q * x, "incorrect slope discrepancy")
    # All three summands are nonnegative for S,Q,C >= 0 and t > 0.
    gap = F(1, 3) * S * t(-1) + 2 * Q * x * x + F(4, 3) * C * Z * Z * t(-4)
    require(P - B * t(-3) == gap, "incorrect bound on P")
    curvature = F(2, 9) * (S * A - 2 * C * Z * Z) * t(-7) - 8 * Q * Z * Z * t(-9)
    require(slope.dA() == curvature, "incorrect curvature")
    print("PASS  Polynomial identities for P - dB/dA, P - B/A and d^2B/dA^2")

    # Synthetic mathematical example only. No empirical fit.
    K = 15
    v, s, q, c = (K * b for b in (F(1), F(6, 5), F(113, 45), F(6, 125)))
    root, z = 5, 50
    point = (root, z, v, s, q, c)
    binding = B.at(*point) / root**3
    true, printed = slope.at(*point), P.at(*point)
    require(binding == F(526, 75), "unexpected binding per nucleon")
    require(true == 0 and printed == F(226, 15), "unexpected slopes")
    print(f"PASS  A=125, Z=50: B/A={binding}, dB/dA={true}, P={printed} (MeV)")

    lo, hi = 124, 126
    require(4**3 < lo < root**3 < hi, "bad interval")
    require(min(s, q, c) > 0, "penalty signs")
    # The first curvature bracket is negative on the entire interval.
    # The second curvature term is nonpositive, so the stationary point
    # is the unique maximum, also when restricted to integer A.
    require(s * hi < 2 * c * z**2, "strict concavity not certified")
    # t > 4, so P > V - 2 S / (3 * 4), dropping two nonnegative terms.
    lower = v - F(2, 3) * s / 4
    require(lower == 12, "positive slope bound not certified")
    print(f"PASS  [124,126]: B peaks uniquely at 125, P > {lower} MeV throughout")


if __name__ == "__main__":
    verify()
