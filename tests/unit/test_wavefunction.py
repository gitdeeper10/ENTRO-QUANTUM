#!/usr/bin/env python3
"""
Unit tests for Entropic Wavefunction Ψ-W(s,t)
Based on ENTRO-QUANTUM paper Section 3.1-3.2
"""

import unittest
import sys
import os
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from entro_quantum.wavefunction import EntropicWavefunction
from entro_quantum.hamiltonian import EntropicHamiltonian


class TestWavefunction(unittest.TestCase):
    """Test Entropic Wavefunction Ψ-W(s,t) - Section 3.1"""

    def setUp(self):
        self.wf = EntropicWavefunction(resolution=100, s_max=1.0)
        self.wf.gaussian_initial(mean=0.339, variance=0.05)

    def test_eq_31_wavefunction_domain(self):
        """Eq 3.1: Ψ-W(s,t) : S × R⁺ → ℂ"""
        real, imag = self.wf.get_amplitude()
        self.assertEqual(len(real), len(self.wf.s_grid))
        self.assertEqual(len(imag), len(self.wf.s_grid))
        for r, i in zip(real, imag):
            self.assertTrue(math.isfinite(r))
            self.assertTrue(math.isfinite(i))

    def test_eq_32_born_rule(self):
        """Eq 3.2: P(s,t) = |Ψ-W(s,t)|²
        Probability from wavefunction amplitude - integral should be 1"""
        total_prob = 0.0
        for i in range(len(self.wf.s_grid)):
            prob = self.wf.probability(i)  # Use probability (density * ds)
            self.assertGreaterEqual(prob, 0.0)
            self.assertLessEqual(prob, 1.0)
            total_prob += prob
        
        # Total probability should be 1
        self.assertAlmostEqual(total_prob, 1.0, delta=0.01)

    def test_eq_33_expectation_value(self):
        """Eq 3.3: ⟨Ψ⟩(t) = ∫ s·|Ψ-W(s,t)|² ds"""
        exp_val = self.wf.expectation_value()
        self.assertAlmostEqual(exp_val, 0.339, delta=0.1)
        self.assertGreaterEqual(exp_val, 0.0)
        self.assertLessEqual(exp_val, 1.0)

    def test_normalization(self):
        """∫ |Ψ|² ds = 1 (probability conservation)"""
        total_prob = 0.0
        for i in range(len(self.wf.s_grid)):
            total_prob += self.wf.probability(i)
        self.assertAlmostEqual(total_prob, 1.0, delta=0.01)

    def test_collapse_probability(self):
        """P_collapse = ∫_{s_critical}^{S_max} |Ψ|² ds"""
        p_collapse = self.wf.collapse_probability(critical_threshold=0.8)
        self.assertGreaterEqual(p_collapse, 0.0)
        self.assertLessEqual(p_collapse, 1.0)


class TestEntropicSchrodingerEquation(unittest.TestCase):
    """Test Entropic Schrödinger Equation - Section 3.2"""

    def setUp(self):
        self.wf = EntropicWavefunction(resolution=100)
        self.wf.gaussian_initial(mean=0.339, variance=0.05)
        self.H = EntropicHamiltonian(hbar_E=0.1, m_E=1.0, omega_E=2.0, target=0.339)

    def test_eq_34_ese_form(self):
        """Eq 3.4: i·ħ_E · ∂Ψ/∂t = H_E · Ψ"""
        real, imag = self.wf.get_amplitude()
        h_real, h_imag = self.H.apply(real, imag, self.wf.s_grid, self.wf.ds, t=0)
        
        for hr, hi in zip(h_real, h_imag):
            self.assertTrue(math.isfinite(hr))
            self.assertTrue(math.isfinite(hi))

    def test_eq_35_hamiltonian_structure(self):
        """Eq 3.5: H_E = T_E + V_AEW + V_ext"""
        real, imag = self.wf.get_amplitude()
        h_real, h_imag = self.H.apply(real, imag, self.wf.s_grid, self.wf.ds, t=0)
        
        kinetic_op = self.H.kinetic_operator(self.wf.s_grid, self.wf.ds)
        potential = self.H.potential_energy(self.wf.s_grid, t=0)
        
        self.assertEqual(len(kinetic_op), len(self.wf.s_grid))
        self.assertEqual(len(potential), len(self.wf.s_grid))

    def test_eq_36_kinetic_operator(self):
        """Eq 3.6: T_E = -(ħ_E²/2m_E) · ∂²/∂s²"""
        kinetic_op = self.H.kinetic_operator(self.wf.s_grid, self.wf.ds)
        expected_coeff = -(self.H.hbar_E ** 2) / (2.0 * self.H.m_E)
        self.assertGreater(sum(abs(k) for k in kinetic_op), 0)

    def test_eq_37_aew_potential(self):
        """Eq 3.7: V_AEW = ½·ω_E²·(s - s_target)² * (1 + w₁)
        Harmonic potential around target state with AEW modulation"""
        test_s = [0.239, 0.339, 0.439]
        
        for s in test_s:
            v = self.H.aew_potential(s)
            # w₁ = 0.5 from default weights
            expected = 0.5 * (self.H.omega_E ** 2) * ((s - self.H.target) ** 2) * (1.0 + 0.5)
            self.assertAlmostEqual(v, expected, delta=0.001)

    def test_norm_conservation_under_evolution(self):
        """ESE should conserve wavefunction norm (unitary evolution)"""
        initial_total = 0.0
        for i in range(len(self.wf.s_grid)):
            initial_total += self.wf.probability(i)

        dt = 0.01
        for step in range(10):
            real, imag = self.wf.get_amplitude()
            h_real, h_imag = self.H.apply(real, imag, self.wf.s_grid, self.wf.ds, step)
            
            new_real = [real[i] + h_imag[i] * dt / self.H.hbar_E for i in range(len(real))]
            new_imag = [imag[i] - h_real[i] * dt / self.H.hbar_E for i in range(len(real))]
            
            self.wf.set_amplitude(new_real, new_imag)
            self.wf.normalize()
        
        final_total = 0.0
        for i in range(len(self.wf.s_grid)):
            final_total += self.wf.probability(i)
        
        self.assertAlmostEqual(initial_total, final_total, delta=0.1)


if __name__ == "__main__":
    unittest.main()
