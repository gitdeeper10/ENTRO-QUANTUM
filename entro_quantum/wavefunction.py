"""
Entropic Wavefunction Ψ-W(s,t)
Complex-valued probability amplitude over stability states
Born rule: P(s,t) = |Ψ-W(s,t)|²
"""

import math
import cmath
from typing import List, Tuple, Optional


class EntropicWavefunction:
    """
    Entropic Wavefunction Ψ-W(s,t) representing probability amplitude
    over stability state space S = [0, S_max].
    """

    def __init__(self, resolution: int = 100, s_max: float = 1.0):
        self.resolution = resolution
        self.s_max = s_max
        self.ds = s_max / resolution
        self.s_grid = [i * self.ds for i in range(resolution + 1)]

        # Complex amplitude array: real + imag
        self.amplitude_real = [0.0] * (resolution + 1)
        self.amplitude_imag = [0.0] * (resolution + 1)

        self._normalized = True

    def gaussian_initial(self, mean: float = 0.3, variance: float = 0.05):
        """Initialize wavefunction as Gaussian wavepacket"""
        sigma = math.sqrt(variance)
        # Correct normalization for probability density (not amplitude)
        # For amplitude: norm = 1/( (2πσ²)^{1/4} )
        norm = 1.0 / ( (2.0 * math.pi * variance) ** 0.25 )

        for i, s in enumerate(self.s_grid):
            # Real part: Gaussian envelope
            self.amplitude_real[i] = norm * math.exp(-((s - mean) ** 2) / (4.0 * variance))
            # Imag part: zero phase initially
            self.amplitude_imag[i] = 0.0

        self.normalize()

    def plane_wave_initial(self, k: float = 1.0):
        """Initialize as plane wave (coherent oscillation)"""
        for i, s in enumerate(self.s_grid):
            self.amplitude_real[i] = math.cos(k * s)
            self.amplitude_imag[i] = math.sin(k * s)

        self.normalize()

    def normalize(self):
        """Normalize wavefunction: ∫|Ψ|² ds = 1"""
        norm_sq = 0.0
        for i in range(len(self.s_grid)):
            prob = self.amplitude_real[i] ** 2 + self.amplitude_imag[i] ** 2
            norm_sq += prob * self.ds

        if norm_sq > 0:
            scale = 1.0 / math.sqrt(norm_sq)
            for i in range(len(self.s_grid)):
                self.amplitude_real[i] *= scale
                self.amplitude_imag[i] *= scale

        self._normalized = True

    def probability_density(self, i: int) -> float:
        """Return probability density P(s_i,t) = |Ψ|² at grid point i"""
        # Probability density can be > 1 (it's a density, not probability)
        # The integral over ds gives total probability = 1
        return self.amplitude_real[i] ** 2 + self.amplitude_imag[i] ** 2

    def probability(self, i: int) -> float:
        """Return probability P(s_i,t) = |Ψ|² * ds at grid point i"""
        return self.probability_density(i) * self.ds

    def expectation_value(self) -> float:
        """Return expectation value ⟨Ψ⟩ = ∫ s·|Ψ|² ds"""
        expectation = 0.0
        for i, s in enumerate(self.s_grid):
            prob = self.probability_density(i)
            expectation += s * prob * self.ds
        return expectation

    def variance(self) -> float:
        """Return variance σ_S² = ⟨s²⟩ - ⟨s⟩²"""
        mean = self.expectation_value()
        expectation_sq = 0.0
        for i, s in enumerate(self.s_grid):
            prob = self.probability_density(i)
            expectation_sq += (s ** 2) * prob * self.ds
        return expectation_sq - (mean ** 2)

    def collapse_probability(self, critical_threshold: float = 0.8) -> float:
        """Return P_collapse = P(s ≥ s_critical)"""
        prob = 0.0
        for i, s in enumerate(self.s_grid):
            if s >= critical_threshold:
                prob += self.probability_density(i) * self.ds
        return min(prob, 1.0)

    def phase(self, i: int) -> float:
        """Return phase angle φ(s_i,t) = atan2(Im, Re)"""
        return math.atan2(self.amplitude_imag[i], self.amplitude_real[i])

    def apply_operator(self, operator_real: List[float], operator_imag: List[float]):
        """Apply linear operator to wavefunction"""
        new_real = [0.0] * len(self.s_grid)
        new_imag = [0.0] * len(self.s_grid)

        for i in range(len(self.s_grid)):
            new_real[i] = (self.amplitude_real[i] * operator_real[i] -
                          self.amplitude_imag[i] * operator_imag[i])
            new_imag[i] = (self.amplitude_real[i] * operator_imag[i] +
                          self.amplitude_imag[i] * operator_real[i])

        self.amplitude_real = new_real
        self.amplitude_imag = new_imag
        self._normalized = False

    def get_amplitude(self) -> Tuple[List[float], List[float]]:
        """Return (real, imag) amplitude arrays"""
        return self.amplitude_real.copy(), self.amplitude_imag.copy()

    def set_amplitude(self, real: List[float], imag: List[float]):
        """Set amplitude arrays"""
        self.amplitude_real = real.copy()
        self.amplitude_imag = imag.copy()
        self._normalized = False
