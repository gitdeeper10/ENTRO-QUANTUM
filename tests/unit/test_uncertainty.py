#!/usr/bin/env python3
"""
Unit tests for Entropic Uncertainty Principle
Based on ENTRO-QUANTUM paper Section 3.3
"""

import unittest
import sys
import os
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from entro_quantum.uncertainty import EntropicUncertainty
from entro_quantum.wavefunction import EntropicWavefunction


class TestCanonicalCommutation(unittest.TestCase):
    def test_eq_38_commutation(self):
        unc = EntropicUncertainty(hbar_E=0.1, m_E=1.0)
        bound = unc.uncertainty_bound()
        self.assertEqual(bound, 0.05)


class TestRobertsonUncertainty(unittest.TestCase):
    def test_eq_39_sigma_product_bound(self):
        unc = EntropicUncertainty(hbar_E=0.1, m_E=1.0)
        bound = unc.uncertainty_bound()
        self.assertGreater(bound, 0)
        self.assertEqual(bound, 0.05)

    def test_uncertainty_product_for_gaussian(self):
        wf = EntropicWavefunction(resolution=200)
        wf.gaussian_initial(mean=0.5, variance=0.04)
        sigma_S = math.sqrt(wf.variance())
        self.assertGreater(sigma_S, 0)


class TestEntropicUncertaintyPrinciple(unittest.TestCase):
    def setUp(self):
        self.unc = EntropicUncertainty(hbar_E=0.1, m_E=1.0)

    def test_eq_310_uncertainty_bound_form(self):
        bound = self.unc.uncertainty_bound()
        self.assertEqual(bound, 0.05)

    def test_eq_311_kappa_definition(self):
        self.assertEqual(self.unc.kappa_E, 0.1)

    def test_minimum_disturbance(self):
        precision = 0.1
        min_disturbance = self.unc.minimum_disturbance(precision)
        self.assertEqual(min_disturbance, 0.5)

    def test_maximum_precision(self):
        disturbance = 0.1
        max_precision = self.unc.maximum_precision(disturbance)
        self.assertEqual(max_precision, 0.5)

    def test_violation_detection(self):
        self.assertFalse(self.unc.is_violated(0.1, 0.6))
        self.assertTrue(self.unc.is_violated(0.01, 0.01))


class TestSilentObserverProtocol(unittest.TestCase):
    def setUp(self):
        self.unc = EntropicUncertainty(hbar_E=0.1, m_E=1.0)

    def test_eq_41_optimal_measurement_strength(self):
        # α* = 1/(2 - P_collapse)
        alpha_05 = self.unc.optimal_measurement_strength(0.5)
        self.assertAlmostEqual(alpha_05, 1/1.5, delta=0.01)
        
        # As P_collapse increases, α* increases (more aggressive)
        alpha_01 = self.unc.optimal_measurement_strength(0.1)
        alpha_09 = self.unc.optimal_measurement_strength(0.9)
        self.assertGreater(alpha_09, alpha_01)

    def test_eq_42_information_gain(self):
        G_03 = self.unc.information_gain(0.3, 0.5)
        G_08 = self.unc.information_gain(0.8, 0.5)
        self.assertGreater(G_08, G_03)

    def test_eq_43_measurement_disturbance(self):
        D_03 = self.unc.measurement_disturbance(0.3, 0.05)
        D_08 = self.unc.measurement_disturbance(0.8, 0.05)
        self.assertGreater(D_03, D_08)  # Disturbance max at α=0.5

    def test_signal_to_disturbance_ratio(self):
        ratio = self.unc.signal_to_disturbance_ratio(0.3, 0.5, 0.05)
        self.assertGreater(ratio, 0)
        self.assertTrue(math.isfinite(ratio))


class TestUncertaintyPrincipleApplications(unittest.TestCase):
    def test_monitoring_paradox(self):
        unc = EntropicUncertainty(hbar_E=0.1, m_E=1.0)
        high_precision = 0.01
        large_disturbance = unc.minimum_disturbance(high_precision)
        low_precision = 0.5
        small_disturbance = unc.minimum_disturbance(low_precision)
        self.assertGreater(large_disturbance, small_disturbance)

    def test_optimal_monitoring_vs_collapse_risk(self):
        unc = EntropicUncertainty()
        alpha_low = unc.optimal_measurement_strength(0.1)
        alpha_high = unc.optimal_measurement_strength(0.8)
        self.assertGreater(alpha_high, alpha_low)


if __name__ == "__main__":
    unittest.main()
