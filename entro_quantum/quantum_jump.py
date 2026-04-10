"""
Quantum Jump Operator Q_k
Discontinuous entropy collapse events via non-Hermitian effective Hamiltonians
"""

import math
import random
from typing import List, Tuple, Optional


class QuantumJumpOperator:
    """
    Quantum Jump Operator for modeling discontinuous entropy collapse.
    Implements Quantum Monte Carlo trajectory method.
    """

    def __init__(self, num_jumps: int = 3, gamma: float = 0.01):
        self.num_jumps = num_jumps
        self.gamma = gamma
        self.jump_operators: List[List[float]] = []
        self.jump_rates: List[float] = []
        self._initialize_jump_operators()

    def _initialize_jump_operators(self):
        """Initialize jump operators Q_k for different collapse modes"""
        for k in range(self.num_jumps):
            operator = [0.0] * 101
            if k == 0:
                for i in range(len(operator)):
                    operator[i] = 0.9
            elif k == 1:
                for i in range(len(operator)):
                    s = i / 100.0
                    operator[i] = 1.0 if s > 0.7 else 0.95
            else:
                for i in range(len(operator)):
                    s = i / 100.0
                    operator[i] = 1.0 if s < 0.3 else 0.95

            self.jump_operators.append(operator)
            self.jump_rates.append(self.gamma * (k + 1))

    def apply_jump(self, psi_real: List[float], psi_imag: List[float],
                   jump_idx: int, ds: float = 0.01) -> Tuple[List[float], List[float]]:
        """
        Apply jump operator Q_k to wavefunction and renormalize.
        """
        if jump_idx >= len(self.jump_operators):
            return psi_real.copy(), psi_imag.copy()

        op = self.jump_operators[jump_idx]
        n = min(len(psi_real), len(op))

        # Apply operator
        new_real = [psi_real[i] * op[i] for i in range(n)]
        new_imag = [psi_imag[i] * op[i] for i in range(n)]

        # Calculate total probability (integral of |Ψ|² ds)
        total_prob = 0.0
        for i in range(n):
            total_prob += (new_real[i] ** 2 + new_imag[i] ** 2) * ds

        # Renormalize to make total probability = 1
        if total_prob > 1e-10:
            scale = 1.0 / math.sqrt(total_prob)
            new_real = [r * scale for r in new_real]
            new_imag = [i * scale for i in new_imag]

        return new_real, new_imag

    def select_jump(self, current_norm: float) -> Optional[int]:
        """Select a jump channel based on current norm."""
        total_rate = sum(self.jump_rates)
        jump_prob = min(0.3, total_rate * current_norm)

        if random.random() < jump_prob:
            r = random.random() * total_rate
            cumulative = 0.0
            for idx, rate in enumerate(self.jump_rates):
                cumulative += rate
                if r < cumulative:
                    return idx
        return None

    def effective_hamiltonian(self, psi_real: List[float], psi_imag: List[float],
                              h_real: List[float], h_imag: List[float]) -> Tuple[List[float], List[float]]:
        """Non-Hermitian effective Hamiltonian H_eff = H_E - (iħ/2) Σ Q_k†Q_k"""
        n = len(psi_real)
        decay = [0.0] * n
        for op in self.jump_operators:
            for i in range(min(n, len(op))):
                decay[i] += op[i] ** 2

        h_eff_real = [h_real[i] for i in range(n)]
        h_eff_imag = [h_imag[i] - 0.5 * decay[i] for i in range(n)]

        return h_eff_real, h_eff_imag
