"""
Silent Observer Protocol
Adaptive weak measurement that reduces disturbance as collapse probability increases
"""

import math
import random
from typing import List, Tuple, Optional


class SilentObserver:
    """
    Silent Observer Protocol for minimally invasive system monitoring.
    Implements weak measurement with adaptive strength α* = 1/(2 - P_collapse)
    """

    def __init__(self, alpha_strong: float = 0.8, alpha_weak: float = 0.3):
        self.alpha_strong = alpha_strong
        self.alpha_weak = alpha_weak
        self.p_collapse_history = []
        self.measurement_history = []

    def optimal_strength(self, collapse_probability: float) -> float:
        """Calculate optimal measurement strength α* = 1/(2 - P_collapse)"""
        if collapse_probability >= 1.0:
            return 0.0
        return 1.0 / (2.0 - collapse_probability)

    def protocol_phase(self, collapse_probability: float) -> str:
        """Determine monitoring phase based on collapse probability"""
        if collapse_probability < 0.05:
            return "AMBIENT"
        elif collapse_probability < 0.30:
            return "ADVISORY"
        elif collapse_probability < 0.90:
            return "SILENT_WATCH"
        else:
            return "CONTROLLED_COLLAPSE"

    def measurement_strength(self, collapse_probability: float) -> float:
        """Determine measurement strength based on protocol phase"""
        phase = self.protocol_phase(collapse_probability)

        if phase == "AMBIENT":
            return self.alpha_strong
        elif phase == "ADVISORY":
            return self.alpha_weak
        elif phase == "SILENT_WATCH":
            return self.optimal_strength(collapse_probability)
        else:  # CONTROLLED_COLLAPSE
            return 0.0

    def weak_measure(self, psi_real: List[float], psi_imag: List[float],
                     s_grid: List[float], alpha: float) -> Tuple[float, List[float], List[float]]:
        """
        Perform weak measurement on wavefunction.
        Returns (measurement_result, new_real, new_imag)
        """
        # Calculate probability distribution
        probs = [r*r + i*i for r, i in zip(psi_real, psi_imag)]

        # Weak measurement operator M_α = (1-α)I + αΠ_s
        # Effect: reduces off-diagonal coherence
        new_real = [r * (1.0 - alpha) for r in psi_real]
        new_imag = [i * (1.0 - alpha) for i in psi_imag]

        # Select measurement outcome based on probabilities
        cumulative = 0.0
        r = random.random()
        measured_s = s_grid[-1]

        for i, (s, p) in enumerate(zip(s_grid, probs)):
            cumulative += p
            if r < cumulative:
                measured_s = s
                # Add projection contribution
                new_real[i] += alpha * psi_real[i]
                new_imag[i] += alpha * psi_imag[i]
                break

        # Renormalize
        norm_sq = sum(r*r + i*i for r, i in zip(new_real, new_imag))
        if norm_sq > 0:
            scale = 1.0 / math.sqrt(norm_sq)
            new_real = [r * scale for r in new_real]
            new_imag = [i * scale for i in new_imag]

        self.measurement_history.append((measured_s, alpha))

        return measured_s, new_real, new_imag

    def information_gain(self, alpha: float, probability: float) -> float:
        """Information gain G = α²·P(s)²"""
        return (alpha ** 2) * (probability ** 2)

    def measurement_disturbance(self, alpha: float, variance: float) -> float:
        """Measurement disturbance D = α·(1-α)·Var[S]"""
        return alpha * (1.0 - alpha) * variance

    def should_isolate(self, collapse_probability: float, critical: float = 0.90) -> bool:
        """Determine if node should be isolated (controlled collapse)"""
        return collapse_probability >= critical
