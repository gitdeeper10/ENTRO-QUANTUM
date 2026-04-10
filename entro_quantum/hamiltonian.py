"""
Entropic Hamiltonian H_E = T_E + V_AEW + V_ext
Kinetic: T_E = -(ħ_E²/2m_E) · ∂²/∂s²
Potential: V_E(s,t) from AEW and external perturbations
"""

import math
from typing import List, Optional, Callable


class EntropicHamiltonian:
    """
    Entropic Hamiltonian operator H_E governing wavefunction evolution.

    Parameters
    ----------
    hbar_E : float
        Entropic Planck constant (units: entropy × time)
    m_E : float
        Entropic inertia (resistance to state changes)
    omega_E : float
        Natural entropy oscillation frequency
    target : float
        Target entropy state Ψ*
    aew_weights : List[float], optional
        AEW weights [w₁, w₂, w₃] from E-LAB-05
    """

    def __init__(self, hbar_E: float = 0.1, m_E: float = 1.0, omega_E: float = 2.0,
                 target: float = 0.339, aew_weights: Optional[List[float]] = None):
        self.hbar_E = hbar_E
        self.m_E = m_E
        self.omega_E = omega_E
        self.target = target

        if aew_weights is None:
            self.aew_weights = [0.5, 0.3, 0.2]
        else:
            self.aew_weights = aew_weights

        self._external_potential = None

    def kinetic_operator(self, s_grid: List[float], ds: float) -> List[float]:
        """
        Kinetic operator T_E = -(ħ_E²/2m_E) · d²/ds²
        Returns real diagonal elements (imag = 0)
        """
        coeff = -(self.hbar_E ** 2) / (2.0 * self.m_E)
        n = len(s_grid)
        operator = [0.0] * n

        # Finite difference Laplacian (2nd order)
        for i in range(n):
            if i == 0:
                # Forward difference at boundary
                operator[i] = coeff * (2.0 * s_grid[i] - s_grid[i+1] - s_grid[i]) / (ds ** 2)
            elif i == n - 1:
                # Backward difference at boundary
                operator[i] = coeff * (2.0 * s_grid[i] - s_grid[i] - s_grid[i-1]) / (ds ** 2)
            else:
                # Central difference
                operator[i] = coeff * (s_grid[i+1] - 2.0 * s_grid[i] + s_grid[i-1]) / (ds ** 2)

        return operator

    def aew_potential(self, s: float) -> float:
        """
        AEW potential V_AEW(s) from E-LAB-05 architecture.
        Quadratic well around target with AEW weight modulation.
        """
        w1 = self.aew_weights[0]
        deviation = s - self.target
        return 0.5 * (self.omega_E ** 2) * (deviation ** 2) * (1.0 + w1)

    def external_potential(self, s: float, t: int, perturbation: float = 0.0) -> float:
        """External perturbation potential V_ext(s,t) from input signals"""
        if self._external_potential is not None:
            return self._external_potential(s, t)
        # Default: sinusoidal perturbation
        return perturbation * math.sin(0.1 * t) * s

    def potential_energy(self, s_grid: List[float], t: int = 0) -> List[float]:
        """Total potential energy V_E(s,t) = V_AEW(s) + V_ext(s,t)"""
        potential = []
        for s in s_grid:
            v_aew = self.aew_potential(s)
            v_ext = self.external_potential(s, t)
            potential.append(v_aew + v_ext)
        return potential

    def apply(self, psi_real: List[float], psi_imag: List[float],
              s_grid: List[float], ds: float, t: int = 0) -> tuple:
        """
        Apply Hamiltonian H_E to wavefunction: H_E·Ψ
        Returns (real_part, imag_part)
        """
        n = len(s_grid)

        # Kinetic term: T_E·Ψ
        kinetic_op = self.kinetic_operator(s_grid, ds)

        # Potential term: V_E·Ψ
        potential = self.potential_energy(s_grid, t)

        result_real = [0.0] * n
        result_imag = [0.0] * n

        for i in range(n):
            # Kinetic contribution (real operator)
            result_real[i] += kinetic_op[i] * psi_real[i]
            result_imag[i] += kinetic_op[i] * psi_imag[i]

            # Potential contribution
            result_real[i] += potential[i] * psi_real[i]
            result_imag[i] += potential[i] * psi_imag[i]

        return result_real, result_imag

    def set_external_potential(self, func: Callable[[float, int], float]):
        """Set custom external potential function V_ext(s,t)"""
        self._external_potential = func
