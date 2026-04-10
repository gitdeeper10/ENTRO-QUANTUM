#!/usr/bin/env python3
"""
ENTRO-QUANTUM Quantum Monte Carlo Simulator Runner
E-LAB-07: Entropic Collapse in Probabilistic State Spaces
"""

import sys
import os
import argparse
import math

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_quantum import (
    EntropicWavefunction,
    EntropicHamiltonian,
    EntropicUncertainty,
    InformationalEntanglement,
    QuantumJumpOperator,
    SilentObserver,
    QuantumMonteCarloSimulator
)


def run_wavefunction_test(resolution=100, steps=500):
    """Test basic wavefunction evolution"""
    print("=" * 70)
    print("🔬 TEST: Wavefunction Evolution")
    print("=" * 70)

    wf = EntropicWavefunction(resolution=resolution)
    wf.gaussian_initial(mean=0.339, variance=0.05)

    print(f"Initial expectation: {wf.expectation_value():.4f}")
    print(f"Initial variance: {wf.variance():.4f}")
    print(f"Initial collapse probability: {wf.collapse_probability():.4f}")

    H = EntropicHamiltonian(hbar_E=0.1, m_E=1.0, omega_E=2.0, target=0.339)

    for step in range(steps):
        real, imag = wf.get_amplitude()
        h_real, h_imag = H.apply(real, imag, wf.s_grid, wf.ds, step)
        # Simple Euler evolution
        new_real = [real[i] + h_imag[i] * 0.01 / 0.1 for i in range(len(real))]
        new_imag = [imag[i] - h_real[i] * 0.01 / 0.1 for i in range(len(imag))]
        wf.set_amplitude(new_real, new_imag)
        wf.normalize()

        if step % 100 == 0:
            print(f"Step {step}: ⟨Ψ⟩={wf.expectation_value():.4f}, Var={wf.variance():.4f}")

    print("\n✅ Wavefunction test complete")
    return wf


def run_uncertainty_test():
    """Test Entropic Uncertainty Principle"""
    print("=" * 70)
    print("🔬 TEST: Entropic Uncertainty Principle")
    print("=" * 70)

    uncertainty = EntropicUncertainty(hbar_E=0.1, m_E=1.0)
    print(f"κ_E = {uncertainty.kappa_E:.4f}")
    print(f"Uncertainty bound: ΔΨ·ΔM ≥ {uncertainty.uncertainty_bound():.4f}")

    alphas = [0.1, 0.3, 0.5, 0.7, 0.9]
    for alpha in alphas:
        collapse_prob = 0.3
        optimal = 1.0 / (2.0 - collapse_prob)
        print(f"\nα={alpha}:")
        print(f"  Optimal α* (P_collapse=0.3): {optimal:.3f}")
        print(f"  Information gain: {uncertainty.information_gain(alpha, 0.5):.4f}")
        print(f"  Disturbance: {uncertainty.measurement_disturbance(alpha, 0.05):.4f}")

    print("\n✅ Uncertainty test complete")


def run_entanglement_test(n_nodes=3, steps=200):
    """Test Informational Entanglement"""
    print("=" * 70)
    print(f"🔬 TEST: Informational Entanglement ({n_nodes} nodes)")
    print("=" * 70)

    entanglement = InformationalEntanglement(n_nodes=n_nodes)

    # Simulate correlated states
    import random
    base = 0.339
    for step in range(steps):
        for i in range(n_nodes):
            # Correlated noise
            noise = math.sin(step * 0.05) * 0.1 + random.random() * 0.05
            psi = base + noise * (1.0 + 0.5 * i)
            entanglement.record_state(i, psi)

    entanglement.update_tensor()

    print("\nEntanglement Tensor E_ij:")
    print("     ", end="")
    for j in range(n_nodes):
        print(f"  Node{j}  ", end="")
    print()
    for i in range(n_nodes):
        print(f"Node{i}: ", end="")
        for j in range(n_nodes):
            val = entanglement.get_entanglement(i, j)
            print(f"{val:.3f}   ", end="")
        print()

    print(f"\nTotal entanglement entropy: {entanglement.total_entanglement_entropy():.4f}")
    print(f"Is entangled (threshold 0.8): {entanglement.is_entangled(threshold=0.8)}")

    print("\n✅ Entanglement test complete")


def run_silent_observer_test():
    """Test Silent Observer Protocol"""
    print("=" * 70)
    print("🔬 TEST: Silent Observer Protocol")
    print("=" * 70)

    observer = SilentObserver()

    collapse_probs = [0.01, 0.10, 0.30, 0.50, 0.70, 0.90]

    print("\nProtocol phases and optimal measurement strengths:")
    print("-" * 60)
    print(f"{'P_collapse':<12} {'Phase':<18} {'α*':<10} {'Action'}")
    print("-" * 60)

    for p in collapse_probs:
        phase = observer.protocol_phase(p)
        alpha = observer.measurement_strength(p)
        if phase == "AMBIENT":
            action = "Normal monitoring"
        elif phase == "ADVISORY":
            action = "Reduce frequency"
        elif phase == "SILENT_WATCH":
            action = "Continuous weak"
        else:
            action = "Isolate node"

        print(f"{p:<12.2f} {phase:<18} {alpha:<10.3f} {action}")

    print("\n✅ Silent Observer test complete")


def run_quantum_jump_test():
    """Test Quantum Jump Operator"""
    print("=" * 70)
    print("🔬 TEST: Quantum Jump Operator")
    print("=" * 70)

    jump_op = QuantumJumpOperator(num_jumps=3, gamma=0.01)

    print(f"Number of jump channels: {jump_op.num_jumps}")
    print(f"Jump rates: {jump_op.jump_rates}")

    # Test jump selection
    print("\nJump selection simulation (10 trials):")
    for _ in range(10):
        jump_idx = jump_op.select_jump(current_norm=1.0)
        if jump_idx is not None:
            print(f"  Jump channel {jump_idx} selected")
        else:
            print("  No jump")

    print("\n✅ Quantum Jump test complete")


def run_full_simulation(n_nodes=3, steps=500, resolution=100):
    """Run full quantum Monte Carlo simulation"""
    print("=" * 70)
    print("🔴 ENTRO-QUANTUM Full Simulation (E-LAB-07)")
    print("=" * 70)
    print(f"Nodes: {n_nodes}")
    print(f"Steps: {steps}")
    print(f"Resolution: {resolution}")
    print(f"ħ_E: 0.1, m_E: 1.0, ω_E: 2.0")
    print("=" * 70)

    simulator = QuantumMonteCarloSimulator(
        resolution=resolution,
        hbar_E=0.1,
        m_E=1.0,
        omega_E=2.0,
        target=0.339,
        n_nodes=n_nodes
    )

    history = simulator.evolve(steps=steps, record_interval=50)
    results = simulator.get_results()

    print("\n📊 Simulation Results:")
    print("-" * 40)
    print(f"Final average Ψ: {results['final_psi_mean']:.4f}")
    print(f"Final average variance: {results['final_variance_avg']:.4f}")
    print(f"Final collapse probability: {results['final_collapse_prob_avg']:.4f}")
    print(f"Entanglement entropy: {results['entanglement_entropy']:.4f}")
    print(f"Is entangled: {results['is_entangled']}")
    print(f"Total steps: {results['total_steps']}")
    print("-" * 40)

    return results


def main():
    parser = argparse.ArgumentParser(description="ENTRO-QUANTUM Simulator")
    parser.add_argument("--test", "-t", choices=["wavefunction", "uncertainty", "entanglement", "observer", "jump", "all"],
                        default="all", help="Test to run")
    parser.add_argument("--nodes", "-n", type=int, default=3, help="Number of nodes")
    parser.add_argument("--steps", "-s", type=int, default=500, help="Simulation steps")
    parser.add_argument("--resolution", "-r", type=int, default=100, help="State space resolution")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")

    args = parser.parse_args()

    if args.test == "wavefunction":
        run_wavefunction_test(resolution=args.resolution, steps=args.steps)
    elif args.test == "uncertainty":
        run_uncertainty_test()
    elif args.test == "entanglement":
        run_entanglement_test(n_nodes=args.nodes, steps=args.steps)
    elif args.test == "observer":
        run_silent_observer_test()
    elif args.test == "jump":
        run_quantum_jump_test()
    else:  # all
        run_wavefunction_test(resolution=args.resolution, steps=100)
        print()
        run_uncertainty_test()
        print()
        run_entanglement_test(n_nodes=args.nodes, steps=200)
        print()
        run_silent_observer_test()
        print()
        run_quantum_jump_test()
        print()
        run_full_simulation(n_nodes=args.nodes, steps=args.steps, resolution=args.resolution)

    return 0


if __name__ == "__main__":
    main()
