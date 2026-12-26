"""Independent consistency checks. Run python -m unittest -v."""

import unittest
from fractions import Fraction as F
from math import fsum

import loop


class BindingTests(unittest.TestCase):
    def test_isobar_sign_and_size(self):
        direct, printed = loop.step_64()
        self.assertEqual(direct, F(1281, 200))
        self.assertEqual(printed, -F(13851, 800))
        self.assertEqual(direct-printed, F(759, 32))
        self.assertAlmostEqual(loop.binding(64, 27)-loop.binding(64, 26), float(direct))
        self.assertAlmostEqual(loop.printed(64, 26.5)[1], float(printed))
        for z in (26, 27):  # Slopes are affine between the endpoints.
            self.assertGreater(loop.corrected(64, z)[1], 0)
            self.assertLess(loop.printed(64, z)[1], 0)

    def test_calculus_against_finite_differences(self):
        h = 0.0001
        for a, z in ((64, 26), (56, 26), (64, 32), (125, 50)):
            da = (loop.binding(a+h, z)-loop.binding(a-h, z))/(2*h)
            dz = (loop.binding(a, z+h)-loop.binding(a, z-h))/(2*h)
            p, r = loop.corrected(a, z)
            self.assertAlmostEqual(da, p, delta=1e-7)
            self.assertAlmostEqual(dz, r, delta=1e-7)

    def test_rational_interval(self):
        lo, hi = loop.circulation_bounds()
        self.assertTrue(F("-0.331787915614274") < lo < hi < F("-0.331787915614273"))
        self.assertLess(hi-lo, F(1, 10**45))

    def test_quadrature_matches_exact_bounds(self):
        for a, z in ((64, 26), (64, 27), (56, 26), (80, 20), (75, 25)):
            low, high = loop.circulation_bounds(a, z)
            self.assertLess(high-low, F(1, 10**40))
            self.assertAlmostEqual(fsum(loop.edges(loop.printed, a, z)), float(low), delta=1e-10)

    def test_corrected_edges_are_energy_differences(self):
        for z in (26, 27):
            vertices = [(64, z), (65, z), (65, z+1), (64, z+1), (64, z)]
            values = [loop.binding(*point) for point in vertices]
            for i, edge in enumerate(loop.edges(loop.corrected, 64, z)):
                self.assertAlmostEqual(edge, values[i+1]-values[i], delta=1e-10)

    def test_zero_asymmetry_control(self):
        k = loop.DEFAULT._replace(q=F(0))
        self.assertEqual(loop.step_64(k)[0], loop.step_64(k)[1])
        self.assertAlmostEqual(fsum(loop.edges(lambda a, z: loop.printed(a, z, k))), 0, delta=1e-10)

    def test_common_smooth_correction(self):
        def perturbed(a, z):
            p, r = loop.printed(a, z)
            # Add the gradient of A^2 Z / 1000 to both components.
            return p+2*a*z/1000, r+a*a/1000

        self.assertAlmostEqual(fsum(loop.edges(perturbed)), fsum(loop.edges(loop.printed)), delta=1e-10)

    def test_sharp_two_cell_bound(self):
        lower, upper, shared = loop.two_cells()
        self.assertTrue(F("0.121653664179116") < lower < upper < F("0.121653664179117"))
        self.assertEqual(shared, F(69, 2080))
        # Evaluate the minimax construction on independently integrated edges.
        first, second = loop.edges(loop.printed), loop.edges(loop.printed, z=27)
        r = (fsum(first)+fsum(second))/6
        self.assertAlmostEqual(abs(r), float(lower), delta=1e-10)
        self.assertAlmostEqual(first[2], -second[0], delta=1e-10)
        for data, residuals in [(first, (r, r, float(shared), r)),
                                (second, (-float(shared), r, r, r))]:
            self.assertAlmostEqual(fsum(x-y for x, y in zip(data, residuals)), 0, delta=1e-10)
            self.assertEqual(max(map(abs, residuals)), abs(r))


if __name__ == "__main__":
    unittest.main()
