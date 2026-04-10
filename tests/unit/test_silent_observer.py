#!/usr/bin/env python3
"""
Unit tests for Silent Observer Protocol
Based on ENTRO-QUANTUM paper Section 4
"""

import unittest
import sys
import os
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from entro_quantum.silent_observer import SilentObserver
from entro_quantum.wavefunction import EntropicWavefunction


class TestSilentObserver(unittest.TestCase):
    def setUp(self):
        self.observer = SilentObserver(alpha_strong=0.8, alpha_weak=0.3)
        self.wf = EntropicWavefunction(resolution=100)
        self.wf.gaussian_initial(mean=0.339, variance=0.05)

    def test_protocol_phases(self):
        phases = {
            0.01: "AMBIENT",
            0.10: "ADVISORY",
            0.50: "SILENT_WATCH",
            0.95: "CONTROLLED_COLLAPSE"
        }
        for p, expected in phases.items():
            self.assertEqual(self.observer.protocol_phase(p), expected)

    def test_measurement_strength_by_phase(self):
        self.assertEqual(self.observer.measurement_strength(0.01), 0.8)
        self.assertEqual(self.observer.measurement_strength(0.10), 0.3)
        alpha_silent = self.observer.measurement_strength(0.50)
        self.assertAlmostEqual(alpha_silent, 1/1.5, delta=0.01)

    def test_optimal_strength_formula(self):
        alpha = self.observer.optimal_strength(0.5)
        self.assertAlmostEqual(alpha, 1/1.5, delta=0.01)

    def test_weak_measurement(self):
        real, imag = self.wf.get_amplitude()
        measured_s, new_real, new_imag = self.observer.weak_measure(
            real, imag, self.wf.s_grid, alpha=0.3
        )
        self.assertGreaterEqual(measured_s, 0.0)
        self.assertLessEqual(measured_s, 1.0)

    def test_information_gain(self):
        G = self.observer.information_gain(0.5, 0.5)
        self.assertEqual(G, 0.0625)

    def test_measurement_disturbance(self):
        D = self.observer.measurement_disturbance(0.5, 0.05)
        self.assertEqual(D, 0.0125)

    def test_should_isolate(self):
        self.assertFalse(self.observer.should_isolate(0.89))
        self.assertTrue(self.observer.should_isolate(0.91))

    def test_section_44_fault_isolation_connection(self):
        self.assertTrue(self.observer.should_isolate(0.95))
        self.assertFalse(self.observer.should_isolate(0.50))


if __name__ == "__main__":
    unittest.main()
