"""
Quantum Monte Carlo Simulator for ENTRO-QUANTUM
Trajectory-based wavefunction simulation with quantum jumps
"""

import math
import random
from typing import List, Dict, Optional, Tuple

from .wavefunction import EntropicWavefunction
from .hamiltonian import EntropicHamiltonian
from .uncertainty import EntropicUncertainty
from .entanglement import InformationalEntanglement
from .quantum_jump import QuantumJumpOperator
from .silent_observer import SilentObserver


class QuantumMonteCarloSimulator:
    """
    Quantum Monte Carlo trajectory simulator for ENTRO-QUANTUM.
    Simulates wavefunction evolution with quantum jumps.
    """

    def __init__(self, resolution: int = 100, hbar_E: float = 0.1,
                 m_E: float = 1.0, omega_E: float = 2.0, target: float = 0.339,
                 n_nodes: int = 1):
        self.resolution = resolution
        self.hbar_E = hbar_E
        self.m_E = m_E
        self.omega_E = omega_E
        self.target = target
        self.n_nodes = n_nodes

        self.dt = 0.01
        self.history = []

        # Initialize components
        self.wavefunctions = []
        for _ in range(n_nodes):
            wf = EntropicWavefunction(resolution=resolution)
            wf.gaussian_initial(mean=target, variance=0.05)
            self.wavefunctions.append(wf)

        self.hamiltonian = EntropicHamiltonian(hbar_E, m_E, omega_E, target)
        self.uncertainty = EntropicUncertainty(hbar_E, m_E)
        self.entanglement = InformationalEntanglement(n_nodes)
        self.jump_operator = QuantumJumpOperator(num_jumps=3)
        self.observer = SilentObserver()

    def evolve(self, steps: int = 1000, record_interval: int = 10) -> List[Dict]:
        """Run quantum Monte Carlo simulation"""
        self.history = []

        for step in range(steps):
            t = step * self.dt

            # Record states
            if step % record_interval == 0:
                self._record_state(step, t)

            # Evolve each node
            for node_id, wf in enumerate(self.wavefunctions):
                self._evolve_node(node_id, wf, t)

            # Update entanglement tensor
            self.entanglement.update_tensor()

            # Check for quantum jumps
            for node_id, wf in enumerate(self.wavefunctions):
                norm = self._compute_norm(wf)
                jump_idx = self.jump_operator.select_jump(norm)
                if jump_idx is not None:
                    self._apply_jump(node_id, wf, jump_idx)

        return self.history

    def _evolve_node(self, node_id: int, wf: EntropicWavefunction, t: float):
        """Evolve single node wavefunction using time-dependent Schrödinger equation"""
        real, imag = wf.get_amplitude()

        # Apply Hamiltonian
        h_real, h_imag = self.hamiltonian.apply(real, imag, wf.s_grid, wf.ds, int(t))

        # Apply effective Hamiltonian (with jumps)
        h_eff_real, h_eff_imag = self.jump_operator.effective_hamiltonian(
            real, imag, h_real, h_imag
        )

        # Time evolution (simplified Euler method)
        # iħ ∂Ψ/∂t = HΨ → ∂Ψ/∂t = -iHΨ/ħ
        new_real = [real[i] + h_eff_imag[i] * self.dt / self.hbar_E for i in range(len(real))]
        new_imag = [imag[i] - h_eff_real[i] * self.dt / self.hbar_E for i in range(len(imag))]

        wf.set_amplitude(new_real, new_imag)
        wf.normalize()

    def _apply_jump(self, node_id: int, wf: EntropicWavefunction, jump_idx: int):
        """Apply quantum jump to wavefunction"""
        real, imag = wf.get_amplitude()
        new_real, new_imag = self.jump_operator.apply_jump(real, imag, jump_idx)
        wf.set_amplitude(new_real, new_imag)
        wf.normalize()

    def _compute_norm(self, wf: EntropicWavefunction) -> float:
        """Compute wavefunction norm"""
        real, imag = wf.get_amplitude()
        norm_sq = sum(r*r + i*i for r, i in zip(real, imag))
        return math.sqrt(norm_sq)

    def _record_state(self, step: int, t: float):
        """Record current simulation state"""
        record = {
            "step": step,
            "time": t,
        }

        for node_id, wf in enumerate(self.wavefunctions):
            psi_mean = wf.expectation_value()
            psi_var = wf.variance()
            collapse_prob = wf.collapse_probability()

            record[f"node_{node_id}_psi"] = psi_mean
            record[f"node_{node_id}_variance"] = psi_var
            record[f"node_{node_id}_collapse_prob"] = collapse_prob

        # Record entanglement
        record["entanglement_tensor"] = [
            [self.entanglement.get_entanglement(i, j) for j in range(self.n_nodes)]
            for i in range(self.n_nodes)
        ]
        record["entanglement_entropy"] = self.entanglement.total_entanglement_entropy()

        self.history.append(record)

    def get_results(self) -> Dict:
        """Get simulation results"""
        if not self.history:
            return {}

        final = self.history[-1]

        # Calculate average collapse probability
        collapse_probs = []
        for node_id in range(self.n_nodes):
            collapse_probs.append(final.get(f"node_{node_id}_collapse_prob", 0.0))

        return {
            "final_psi_mean": sum(final.get(f"node_{i}_psi", 0.0) for i in range(self.n_nodes)) / self.n_nodes,
            "final_variance_avg": sum(final.get(f"node_{i}_variance", 0.0) for i in range(self.n_nodes)) / self.n_nodes,
            "final_collapse_prob_avg": sum(collapse_probs) / self.n_nodes,
            "entanglement_entropy": final.get("entanglement_entropy", 0.0),
            "total_steps": len(self.history),
            "is_entangled": self.entanglement.is_entangled()
        }

    def simulate_uncertainty_test(self, alphas: List[float]) -> List[Dict]:
        """Test uncertainty principle across measurement strengths"""
        results = []

        for alpha in alphas:
            # Reset wavefunction
            wf = EntropicWavefunction(resolution=self.resolution)
            wf.gaussian_initial(mean=self.target, variance=0.05)

            # Perform weak measurement
            real, imag = wf.get_amplitude()
            measured_s, new_real, new_imag = self.observer.weak_measure(
                real, imag, wf.s_grid, alpha
            )

            # Compute precision and disturbance
            precision = abs(measured_s - self.target)
            variance = wf.variance()
            disturbance = self.observer.measurement_disturbance(alpha, variance)

            results.append({
                "alpha": alpha,
                "measured_s": measured_s,
                "precision": precision,
                "disturbance": disturbance,
                "product": precision * disturbance,
                "bound": self.uncertainty.uncertainty_bound()
            })

        return results
