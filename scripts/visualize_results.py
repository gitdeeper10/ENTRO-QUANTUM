#!/usr/bin/env python3
"""
Visualize ENTRO-QUANTUM simulation results
"""

import sys
import os
import json
import math

def visualize_wavefunction(real, imag, s_grid):
    """ASCII visualization of wavefunction"""
    print("\n📊 Wavefunction |Ψ(s)|²:")
    print("-" * 50)
    
    # Calculate probability density
    probs = [r*r + i*i for r, i in zip(real, imag)]
    max_prob = max(probs)
    
    for i, (s, p) in enumerate(zip(s_grid, probs)):
        bar_length = int(40 * p / max_prob) if max_prob > 0 else 0
        bar = "█" * bar_length
        if bar_length == 0:
            bar = "·"
        print(f"s={s:.2f} | {bar}")
    
    print("-" * 50)


def visualize_entanglement_tensor(tensor):
    """ASCII visualization of entanglement tensor"""
    n = len(tensor)
    print("\n🔗 Entanglement Tensor E_ij:")
    print("     ", end="")
    for j in range(n):
        print(f"  N{j}  ", end="")
    print()
    
    for i in range(n):
        print(f"N{i}: ", end="")
        for j in range(n):
            val = tensor[i][j]
            if i == j:
                print(f"  —  ", end="")
            elif val > 0.7:
                print(f" 🔴{val:.2f}", end="")
            elif val > 0.4:
                print(f" 🟡{val:.2f}", end="")
            else:
                print(f" 🟢{val:.2f}", end="")
        print()


def visualize_collapse_risk(collapse_prob):
    """ASCII visualization of collapse risk"""
    print("\n⚠️ Collapse Risk Assessment:")
    print("-" * 50)
    
    bar_length = int(40 * collapse_prob)
    bar = "█" * bar_length + "░" * (40 - bar_length)
    
    print(f"P_collapse: {collapse_prob:.2%} [{bar}]")
    
    if collapse_prob < 0.05:
        print("Status: 🟢 AMBIENT - Normal operation")
    elif collapse_prob < 0.30:
        print("Status: 🟡 ADVISORY - Reduce monitoring frequency")
    elif collapse_prob < 0.90:
        print("Status: 🟠 SILENT WATCH - Continuous weak measurement")
    else:
        print("Status: 🔴 CONTROLLED COLLAPSE - Isolate node")
    
    print("-" * 50)


def visualize_uncertainty_tradeoff(precision, disturbance, bound):
    """ASCII visualization of uncertainty principle"""
    print("\n📐 Entropic Uncertainty Principle:")
    print("-" * 50)
    
    product = precision * disturbance
    ratio = product / bound if bound > 0 else 0
    
    print(f"ΔΨ (precision): {precision:.4f}")
    print(f"ΔM (disturbance): {disturbance:.4f}")
    print(f"Product: {product:.4f}")
    print(f"Bound: {bound:.4f}")
    print(f"Ratio: {ratio:.2f}x bound")
    
    if ratio >= 1.0:
        print("Status: ✅ Uncertainty principle satisfied")
    else:
        print("Status: ❌ Uncertainty principle VIOLATED")
    
    print("-" * 50)


if __name__ == "__main__":
    print("=" * 50)
    print("ENTRO-QUANTUM Results Visualizer")
    print("=" * 50)
    
    # Example visualization
    s_grid = [i / 10 for i in range(11)]
    real = [math.exp(-((s - 0.339)**2) / 0.1) for s in s_grid]
    imag = [0.0] * len(s_grid)
    
    visualize_wavefunction(real, imag, s_grid)
    
    tensor = [[0.0, 0.85, 0.12], [0.85, 0.0, 0.78], [0.12, 0.78, 0.0]]
    visualize_entanglement_tensor(tensor)
    
    visualize_collapse_risk(0.25)
    
    visualize_uncertainty_tradeoff(0.1, 0.6, 0.05)
