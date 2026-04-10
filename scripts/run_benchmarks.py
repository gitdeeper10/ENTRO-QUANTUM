#!/usr/bin/env python3
"""
Benchmark runner for ENTRO-QUANTUM
"""

import time
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_quantum import QuantumMonteCarloSimulator


def benchmark_resolution():
    """Benchmark different state space resolutions"""
    print("Benchmarking resolution scaling...")
    resolutions = [50, 100, 200]

    for res in resolutions:
        start = time.time()
        sim = QuantumMonteCarloSimulator(resolution=res, n_nodes=1)
        sim.evolve(steps=100, record_interval=50)
        elapsed = time.time() - start
        print(f"  Resolution {res}: {elapsed:.2f}s")


def benchmark_nodes():
    """Benchmark node count scaling"""
    print("Benchmarking node count scaling...")
    node_counts = [1, 2, 3, 5]

    for n in node_counts:
        start = time.time()
        sim = QuantumMonteCarloSimulator(resolution=50, n_nodes=n)
        sim.evolve(steps=100, record_interval=50)
        elapsed = time.time() - start
        print(f"  Nodes {n}: {elapsed:.2f}s")


if __name__ == "__main__":
    print("=" * 50)
    print("ENTRO-QUANTUM Benchmarks")
    print("=" * 50)
    benchmark_resolution()
    print()
    benchmark_nodes()
