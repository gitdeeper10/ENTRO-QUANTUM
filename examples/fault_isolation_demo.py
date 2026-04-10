#!/usr/bin/env python3
"""
Fault isolation demonstration using Silent Observer Protocol
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_quantum import SilentObserver, EntropicWavefunction


def simulate_collapse_sequence():
    """Simulate increasing collapse probability and observer response"""
    print("=" * 60)
    print("Fault Isolation Demonstration")
    print("=" * 60)
    
    observer = SilentObserver()
    
    # Simulate increasing collapse risk
    collapse_probs = [0.01, 0.10, 0.20, 0.35, 0.55, 0.75, 0.88, 0.95]
    
    print("\n📈 Monitoring sequence:")
    print("-" * 60)
    
    for p in collapse_probs:
        phase = observer.protocol_phase(p)
        alpha = observer.measurement_strength(p)
        isolate = observer.should_isolate(p)
        
        status = "🔴 ISOLATE" if isolate else "✅ MONITOR"
        print(f"P_collapse={p:.2f} | Phase={phase:<15} | α={alpha:.3f} | {status}")
        
        # In real implementation, would isolate node here
        if isolate:
            print(f"\n⚠️ NODE ISOLATED at P_collapse={p:.2f}")
            break
    
    print("-" * 60)
    print("\n✅ Fault isolation protocol ready")


if __name__ == "__main__":
    simulate_collapse_sequence()
