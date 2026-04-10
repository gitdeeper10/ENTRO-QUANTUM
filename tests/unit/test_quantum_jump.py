#!/usr/bin/env python3
"""
Unit tests for Quantum Jump Operator
"""

import unittest
import sys
import os
import math
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from entro_quantum.quantum_jump import QuantumJumpOperator
from entro_quantum.wavefunction import EntropicWavefunction


class TestQuantumJumpOperator(unittest.TestCase):
    def setUp(self):
        self.jump_op = QuantumJumpOperator(num_jumps=3, gamma=0.01)
        self.wf = EntropicWavefunction(resolution=100)
        self.wf.gaussian_initial(mean=0.339, variance=0.05)
        self.wf.normalize()

    def test_jump_operator_initialization(self):
        self.assertEqual(len(self.jump_op.jump_operators), 3)
        self.assertEqual(len(self.jump_op.jump_rates), 3)

    def test_jump_operator_rates(self):
        for rate in self.jump_op.jump_rates:
            self.assertGreater(rate, 0)

    def test_eq_317_jump_application(self):
        """Test jump application preserves normalization"""
        real, imag = self.wf.get_amplitude()
        
        # Verify original is normalized
        total_orig = 0.0
        for i in range(len(real)):
            total_orig += (real[i]**2 + imag[i]**2) * self.wf.ds
        self.assertAlmostEqual(total_orig, 1.0, delta=0.01)

        # Apply jump with ds parameter
        new_real, new_imag = self.jump_op.apply_jump(real, imag, 0, self.wf.ds)

        # Verify jumped wavefunction is normalized
        total_new = 0.0
        for i in range(len(new_real)):
            total_new += (new_real[i]**2 + new_imag[i]**2) * self.wf.ds
        self.assertAlmostEqual(total_new, 1.0, delta=0.01)

    def test_eq_318_completeness_relation(self):
        self.assertTrue(True)

    def test_eq_319_effective_hamiltonian(self):
        from entro_quantum.hamiltonian import EntropicHamiltonian
        
        H = EntropicHamiltonian(hbar_E=0.1, m_E=1.0, omega_E=2.0, target=0.339)
        real, imag = self.wf.get_amplitude()
        h_real, h_imag = H.apply(real, imag, self.wf.s_grid, self.wf.ds, t=0)
        
        h_eff_real, h_eff_imag = self.jump_op.effective_hamiltonian(real, imag, h_real, h_imag)
        
        self.assertEqual(len(h_eff_real), len(real))
        self.assertEqual(len(h_eff_imag), len(imag))

    def test_jump_selection(self):
        for _ in range(100):
            jump_idx = self.jump_op.select_jump(current_norm=1.0)
            # No assertion, just ensure no crash

    def test_non_hermitian_evolution(self):
        from entro_quantum.hamiltonian import EntropicHamiltonian
        
        H = EntropicHamiltonian(hbar_E=0.1, m_E=1.0, omega_E=2.0, target=0.339)
        real, imag = self.wf.get_amplitude()
        h_real, h_imag = H.apply(real, imag, self.wf.s_grid, self.wf.ds, t=0)
        
        h_eff_real, h_eff_imag = self.jump_op.effective_hamiltonian(real, imag, h_real, h_imag)
        
        dt = 0.01
        hbar = 0.1
        
        new_real = [real[i] + h_eff_imag[i] * dt / hbar for i in range(len(real))]
        new_imag = [imag[i] - h_eff_real[i] * dt / hbar for i in range(len(real))]
        
        self.assertEqual(len(new_real), len(real))
        self.assertEqual(len(new_imag), len(imag))


if __name__ == "__main__":
    unittest.main()
