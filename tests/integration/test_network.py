import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from entro_quantum import QuantumMonteCarloSimulator


class TestNetworkIntegration(unittest.TestCase):
    def test_single_node_simulation(self):
        sim = QuantumMonteCarloSimulator(n_nodes=1, resolution=50)
        results = sim.evolve(steps=50, record_interval=10)
        self.assertGreater(len(results), 0)

    def test_multi_node_simulation(self):
        sim = QuantumMonteCarloSimulator(n_nodes=3, resolution=50)
        results = sim.evolve(steps=50, record_interval=10)
        self.assertGreater(len(results), 0)

    def test_entanglement_detection(self):
        sim = QuantumMonteCarloSimulator(n_nodes=3, resolution=50)
        sim.evolve(steps=100, record_interval=20)
        final = sim.get_results()
        self.assertIsNotNone(final.get("entanglement_entropy"))


if __name__ == "__main__":
    unittest.main()
