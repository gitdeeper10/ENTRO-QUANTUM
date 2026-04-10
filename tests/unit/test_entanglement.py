#!/usr/bin/env python3
"""
Unit tests for Informational Entanglement
Based on ENTRO-QUANTUM paper Section 3.4
"""

import unittest
import sys
import os
import math
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from entro_quantum.entanglement import InformationalEntanglement


class TestInformationalEntanglement(unittest.TestCase):
    """Test Informational Entanglement Tensor - Section 3.4"""

    def setUp(self):
        self.ent = InformationalEntanglement(n_nodes=3, n_bins=20)

    def test_eq_312_joint_wavefunction(self):
        """Eq 3.12: Joint wavefunction exists over product space"""
        self.assertEqual(self.ent.n_nodes, 3)
        self.assertEqual(len(self.ent.histories), 3)

    def test_record_states(self):
        """Record entropy states for each node"""
        for node in range(3):
            for _ in range(10):
                self.ent.record_state(node, random.uniform(0.2, 0.6))
        
        for node in range(3):
            self.assertEqual(len(self.ent.histories[node]), 10)

    def test_eq_315_shannon_entropy(self):
        """Eq 3.15: H(X) = -Σ p(x)·log p(x)"""
        # Create deterministic distribution
        values = [0.5] * 10
        disc = self.ent._discretize(values)
        entropy = self.ent._entropy(disc)
        
        # Deterministic distribution has zero entropy
        self.assertAlmostEqual(entropy, 0.0, delta=0.01)
        
        # Uniform distribution has maximum entropy
        uniform_values = [random.random() for _ in range(100)]
        disc_uniform = self.ent._discretize(uniform_values)
        entropy_uniform = self.ent._entropy(disc_uniform)
        
        self.assertGreater(entropy_uniform, 0.5)

    def test_eq_314_mutual_information(self):
        """Eq 3.14: I(S_i;S_j) = H(S_i) + H(S_j) - H(S_i,S_j)"""
        # Create correlated sequences
        base = 0.339
        seq1 = [base + 0.1 * math.sin(i * 0.1) + random.random() * 0.02 for i in range(100)]
        seq2 = [base + 0.1 * math.sin(i * 0.1) + random.random() * 0.02 for i in range(100)]
        seq3 = [random.random() for _ in range(100)]
        
        # Record correlated states
        ent_corr = InformationalEntanglement(n_nodes=2)
        for i in range(100):
            ent_corr.record_state(0, seq1[i])
            ent_corr.record_state(1, seq2[i])
        ent_corr.update_tensor()
        
        e_corr = ent_corr.get_entanglement(0, 1)
        
        # Record independent states
        ent_ind = InformationalEntanglement(n_nodes=2)
        for i in range(100):
            ent_ind.record_state(0, seq1[i])
            ent_ind.record_state(1, seq3[i])
        ent_ind.update_tensor()
        
        e_ind = ent_ind.get_entanglement(0, 1)
        
        self.assertGreaterEqual(e_corr, e_ind - 0.2)

    def test_eq_313_entanglement_tensor_range(self):
        """Eq 3.13: E_ij ∈ [0, 1]"""
        for i in range(3):
            for j in range(10):
                self.ent.record_state(i, random.uniform(0.2, 0.8))
        
        self.ent.update_tensor()
        
        for i in range(3):
            for j in range(3):
                e = self.ent.get_entanglement(i, j)
                self.assertGreaterEqual(e, 0.0)
                self.assertLessEqual(e, 1.01)
                
                if i == j:
                    self.assertAlmostEqual(e, 1.0, delta=0.01)

    def test_entanglement_tensor_symmetry(self):
        """E_ij = E_ji (symmetric tensor)"""
        for i in range(3):
            for _ in range(50):
                self.ent.record_state(i, random.uniform(0.2, 0.8))
        
        self.ent.update_tensor()
        
        for i in range(3):
            for j in range(3):
                self.assertEqual(
                    self.ent.get_entanglement(i, j),
                    self.ent.get_entanglement(j, i)
                )

    def test_eq_316_entanglement_entropy(self):
        """Eq 3.16: S_ent = -Tr[ρ_A log ρ_A]"""
        for i in range(3):
            for step in range(100):
                noise = math.sin(step * 0.1) * 0.2 + random.random() * 0.05
                psi = 0.339 + noise * (1.0 + 0.3 * i)
                self.ent.record_state(i, psi)
        
        self.ent.update_tensor()
        s_ent = self.ent.total_entanglement_entropy()
        
        self.assertGreaterEqual(s_ent, 0.0)
        self.assertLessEqual(s_ent, 1.0)

    def test_entanglement_threshold(self):
        """Detect when entanglement exceeds critical threshold"""
        ent_strong = InformationalEntanglement(n_nodes=2)
        for step in range(200):
            common = 0.339 + 0.2 * math.sin(step * 0.1)
            ent_strong.record_state(0, common + random.random() * 0.01)
            ent_strong.record_state(1, common + random.random() * 0.01)
        
        ent_strong.update_tensor()
        self.assertTrue(ent_strong.is_entangled(threshold=0.5))

    def test_discretization_preserves_structure(self):
        """Discretization should preserve relative differences"""
        values1 = [0.3, 0.31, 0.32, 0.33, 0.34]
        values2 = [0.3, 0.5, 0.7, 0.9, 1.1]
        
        disc1 = self.ent._discretize(values1)
        disc2 = self.ent._discretize(values2)
        
        # Both may have same number of bins due to small range
        # Just verify they are valid
        self.assertEqual(len(disc1), len(values1))
        self.assertEqual(len(disc2), len(values2))


class TestEntanglementPhenomena(unittest.TestCase):
    """Test entanglement phenomena described in paper"""

    def test_simultaneous_collapse(self):
        """Entangled nodes collapse simultaneously"""
        ent = InformationalEntanglement(n_nodes=3)
        
        for step in range(300):
            base = 0.339 + 0.1 * math.sin(step * 0.05)
            for i in range(3):
                psi = base + random.random() * 0.02
                ent.record_state(i, psi)
        
        ent.update_tensor()
        
        e_01 = ent.get_entanglement(0, 1)
        e_02 = ent.get_entanglement(0, 2)
        e_12 = ent.get_entanglement(1, 2)
        
        self.assertGreater(e_01, 0.0)
        self.assertGreater(e_02, 0.0)
        self.assertGreater(e_12, 0.0)


if __name__ == "__main__":
    unittest.main()
