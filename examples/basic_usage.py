#!/usr/bin/env python3
"""
Basic usage example for ENTRO-QUANTUM
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_quantum import (
    EntropicWavefunction,
    EntropicHamiltonian,
    EntropicUncertainty,
    SilentObserver
)


def main():
    print("=" * 60)
    print("ENTRO-QUANTUM Basic Usage Example")
    print("=" * 60)

    # 1. Create entropic wavefunction
    print("\n1. Creating entropic wavefunction...")
    psi = EntropicWavefunction(resolution=100)
    psi.gaussian_initial(mean=0.339, variance=0.05)
    print(f"   Expectation value: {psi.expectation_value():.4f}")
    print(f"   Variance: {psi.variance():.4f}")
    print(f"   Collapse probability: {psi.collapse_probability():.4f}")

    # 2. Create Hamiltonian
    print("\n2. Creating entropic Hamiltonian...")
    H = EntropicHamiltonian(hbar_E=0.1, m_E=1.0, omega_E=2.0, target=0.339)
    print(f"   ħ_E = {H.hbar_E}, m_E = {H.m_E}, ω_E = {H.omega_E}")

    # 3. Uncertainty principle
    print("\n3. Entropic Uncertainty Principle...")
    unc = EntropicUncertainty(hbar_E=0.1, m_E=1.0)
    print(f"   κ_E = {unc.kappa_E:.4f}")
    print(f"   Bound: ΔΨ·ΔM ≥ {unc.uncertainty_bound():.4f}")

    # 4. Silent Observer
    print("\n4. Silent Observer Protocol...")
    observer = SilentObserver()
    for p in [0.01, 0.3, 0.7, 0.95]:
        alpha = observer.measurement_strength(p)
        phase = observer.protocol_phase(p)
        print(f"   P_collapse={p:.2f} → α={alpha:.3f}, Phase={phase}")

    print("\n✅ Example completed successfully!")


if __name__ == "__main__":
    main()
