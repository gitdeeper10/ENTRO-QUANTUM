"""
ENTRO-QUANTUM: Entropic Collapse in Probabilistic State Spaces of Artificial Intelligence
E-LAB-07 · EntropyLab Research Program

Builds upon ENTRO-NET (E-LAB-06) and extends to quantum-inspired probabilistic mechanics.
True intelligence is not the elimination of uncertainty — it is the art of acting optimally within it.
"""

__version__ = "1.0.0"
__author__ = "Samir Baladi"
__doi__ = "10.5281/zenodo.19478805"
__lab__ = "E-LAB-07"
__title__ = "ENTRO-QUANTUM"
__description__ = "Entropic Collapse in Probabilistic State Spaces of Artificial Intelligence"

from .wavefunction import EntropicWavefunction
from .hamiltonian import EntropicHamiltonian
from .uncertainty import EntropicUncertainty
from .entanglement import InformationalEntanglement
from .quantum_jump import QuantumJumpOperator
from .silent_observer import SilentObserver
from .simulator import QuantumMonteCarloSimulator

__all__ = [
    "EntropicWavefunction",
    "EntropicHamiltonian",
    "EntropicUncertainty",
    "InformationalEntanglement",
    "QuantumJumpOperator",
    "SilentObserver",
    "QuantumMonteCarloSimulator",
]
