"""
Entropic Uncertainty Principle
ΔΨ · ΔM ≥ κ_E / 2

Where:
- ΔΨ: measurement precision (entropy localization)
- ΔM: measurement-induced disturbance
- κ_E = ħ_E / m_E
"""

import math
from typing import Tuple


class EntropicUncertainty:
    """
    Entropic Uncertainty Principle implementation.
    Provides fundamental bound on monitoring precision vs disturbance.
    """

    def __init__(self, hbar_E: float = 0.1, m_E: float = 1.0):
        self.hbar_E = hbar_E
        self.m_E = m_E
        self.kappa_E = hbar_E / m_E

    def uncertainty_bound(self) -> float:
        """Return minimum product ΔΨ·ΔM ≥ κ_E/2"""
        return self.kappa_E / 2.0

    def minimum_disturbance(self, precision: float) -> float:
        """
        Given measurement precision ΔΨ, return minimum unavoidable disturbance ΔM.
        ΔM ≥ (κ_E/2) / ΔΨ
        """
        if precision <= 0:
            return float('inf')
        return self.uncertainty_bound() / precision

    def maximum_precision(self, disturbance: float) -> float:
        """
        Given acceptable disturbance ΔM, return maximum achievable precision ΔΨ.
        ΔΨ ≤ (κ_E/2) / ΔM
        """
        if disturbance <= 0:
            return float('inf')
        return self.uncertainty_bound() / disturbance

    def compute_product(self, precision: float, disturbance: float) -> float:
        """Compute actual product ΔΨ·ΔM"""
        return precision * disturbance

    def is_violated(self, precision: float, disturbance: float) -> bool:
        """Check if uncertainty principle is violated"""
        return self.compute_product(precision, disturbance) < self.uncertainty_bound()

    def optimal_measurement_strength(self, collapse_probability: float) -> float:
        """
        Optimal weak measurement strength α* = 1/(2 - P_collapse)
        As collapse probability increases, optimal strength decreases.
        """
        if collapse_probability >= 1.0:
            return 0.0
        return 1.0 / (2.0 - collapse_probability)

    def information_gain(self, alpha: float, probability: float) -> float:
        """Information gain G = α²·|⟨Ψ|Π_s|Ψ⟩|²"""
        return (alpha ** 2) * (probability ** 2)

    def measurement_disturbance(self, alpha: float, variance: float) -> float:
        """Measurement disturbance D = α·(1-α)·Var[S]"""
        return alpha * (1.0 - alpha) * variance

    def signal_to_disturbance_ratio(self, alpha: float, probability: float, variance: float) -> float:
        """Signal-to-disturbance ratio G/D"""
        gain = self.information_gain(alpha, probability)
        disturbance = self.measurement_disturbance(alpha, variance)
        if disturbance <= 0:
            return float('inf')
        return gain / disturbance
