#!/usr/bin/env python3
"""
Multi-node quantum entanglement simulation example
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_quantum import QuantumMonteCarloSimulator


def main():
    print("=" * 60)
    print("Multi-Node Entanglement Simulation")
    print("=" * 60)

    # Run simulation with 3 nodes
    simulator = QuantumMonteCarloSimulator(
        resolution=50,
        hbar_E=0.1,
        m_E=1.0,
        omega_E=2.0,
        target=0.339,
        n_nodes=3
    )

    results = simulator.evolve(steps=200, record_interval=20)
    final = simulator.get_results()

    print(f"\n📊 Results:")
    print(f"   Final average Ψ: {final['final_psi_mean']:.4f}")
    print(f"   Final variance: {final['final_variance_avg']:.4f}")
    print(f"   Entanglement entropy: {final['entanglement_entropy']:.4f}")
    print(f"   Is entangled: {final['is_entangled']}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
