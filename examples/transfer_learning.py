#!/usr/bin/env python3
"""
Transfer learning example: AEW weights as quantum potential
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_quantum import EntropicHamiltonian, EntropicWavefunction


def demonstrate_aew_potential():
    """Demonstrate AEW weights from E-LAB-05 as quantum potential"""
    print("=" * 60)
    print("AEW to Quantum Potential Transfer")
    print("=" * 60)
    
    # AEW weights from ENTRO-EVO (E-LAB-05)
    # Scraper regime: velocity-dominated
    weights_scraper = [0.28, 0.54, 0.18]
    # LLM regime: state-dominated
    weights_llm = [0.61, 0.22, 0.17]
    
    print("\n📊 AEW Weights Transfer:")
    print(f"  Scraper weights: {weights_scraper}")
    print(f"  LLM weights: {weights_llm}")
    
    # Create Hamiltonian with different AEW weights
    H_scraper = EntropicHamiltonian(aew_weights=weights_scraper, target=0.339)
    H_llm = EntropicHamiltonian(aew_weights=weights_llm, target=0.339)
    
    # Test potential at different states
    s_values = [0.1, 0.339, 0.5, 0.7, 0.9]
    
    print("\n📐 Quantum Potential V_AEW(s) at different states:")
    print("-" * 50)
    print(f"{'s':<8} {'Scraper V(s)':<15} {'LLM V(s)':<15} {'Difference'}")
    print("-" * 50)
    
    for s in s_values:
        v_scraper = H_scraper.aew_potential(s)
        v_llm = H_llm.aew_potential(s)
        diff = v_llm - v_scraper
        print(f"{s:<8.3f} {v_scraper:<15.4f} {v_llm:<15.4f} {diff:+.4f}")
    
    print("-" * 50)
    print("\n✅ AEW successfully transferred to quantum potential")


if __name__ == "__main__":
    demonstrate_aew_potential()
