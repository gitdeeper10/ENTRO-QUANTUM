"""
Informational Entanglement Tensor E_ij
Measures non-local correlations between distributed nodes
E_ij = I(S_i ; S_j) / min[H(S_i), H(S_j)] ∈ [0, 1]
"""

import math
from typing import List, Tuple, Dict
from collections import defaultdict


class InformationalEntanglement:
    """
    Informational Entanglement Tensor for distributed systems.
    Quantifies non-local correlations between network nodes.
    """

    def __init__(self, n_nodes: int, n_bins: int = 20):
        self.n_nodes = n_nodes
        self.n_bins = n_bins
        self.histories: Dict[int, List[float]] = {i: [] for i in range(n_nodes)}
        self.entanglement_tensor: List[List[float]] = [[0.0] * n_nodes for _ in range(n_nodes)]

    def record_state(self, node_id: int, psi: float):
        """Record entropy state for a node"""
        self.histories[node_id].append(psi)

    def _discretize(self, values: List[float]) -> List[int]:
        """Discretize continuous values into bins"""
        if not values:
            return []
        min_val = min(values)
        max_val = max(values)
        if max_val == min_val:
            return [0] * len(values)

        bin_width = (max_val - min_val) / self.n_bins
        return [min(int((v - min_val) / bin_width), self.n_bins - 1) for v in values]

    def _entropy(self, discretized: List[int]) -> float:
        """Shannon entropy H(X) = -Σ p(x)·log p(x)"""
        if not discretized:
            return 0.0

        counts = defaultdict(int)
        for val in discretized:
            counts[val] += 1

        n = len(discretized)
        entropy = 0.0
        for count in counts.values():
            p = count / n
            entropy -= p * math.log(p)
        return entropy

    def _mutual_information(self, x: List[int], y: List[int]) -> float:
        """Mutual information I(X;Y) = H(X) + H(Y) - H(X,Y)"""
        if len(x) != len(y) or not x:
            return 0.0

        n = len(x)
        # Joint distribution
        joint_counts = defaultdict(int)
        for xi, yi in zip(x, y):
            joint_counts[(xi, yi)] += 1

        # Marginal distributions
        x_counts = defaultdict(int)
        y_counts = defaultdict(int)
        for xi, yi in zip(x, y):
            x_counts[xi] += 1
            y_counts[yi] += 1

        # Entropies
        h_x = sum(-(c / n) * math.log(c / n) for c in x_counts.values())
        h_y = sum(-(c / n) * math.log(c / n) for c in y_counts.values())

        h_joint = sum(-(c / n) * math.log(c / n) for c in joint_counts.values())

        return h_x + h_y - h_joint

    def compute_entanglement(self, node_i: int, node_j: int) -> float:
        """Compute entanglement E_ij between two nodes"""
        if node_i == node_j:
            return 1.0

        history_i = self.histories.get(node_i, [])
        history_j = self.histories.get(node_j, [])

        if len(history_i) < 2 or len(history_j) < 2:
            return 0.0

        # Align lengths
        min_len = min(len(history_i), len(history_j))
        aligned_i = history_i[-min_len:]
        aligned_j = history_j[-min_len:]

        # Discretize
        disc_i = self._discretize(aligned_i)
        disc_j = self._discretize(aligned_j)

        # Compute mutual information
        mi = self._mutual_information(disc_i, disc_j)

        # Compute marginal entropies
        h_i = self._entropy(disc_i)
        h_j = self._entropy(disc_j)

        if min(h_i, h_j) == 0:
            return 0.0

        # E_ij = I / min(H_i, H_j)
        return mi / min(h_i, h_j)

    def update_tensor(self):
        """Update full entanglement tensor for all node pairs"""
        for i in range(self.n_nodes):
            for j in range(self.n_nodes):
                if i <= j:
                    self.entanglement_tensor[i][j] = self.compute_entanglement(i, j)
                    self.entanglement_tensor[j][i] = self.entanglement_tensor[i][j]

    def get_entanglement(self, i: int, j: int) -> float:
        """Get entanglement value for node pair (i,j)"""
        return self.entanglement_tensor[i][j]

    def total_entanglement_entropy(self) -> float:
        """Compute entanglement entropy S_ent = -Tr[ρ_A log ρ_A]"""
        # Simplified: average of all pairwise entanglements
        total = 0.0
        count = 0
        for i in range(self.n_nodes):
            for j in range(i + 1, self.n_nodes):
                total += self.entanglement_tensor[i][j]
                count += 1
        return total / count if count > 0 else 0.0

    def is_entangled(self, threshold: float = 0.8) -> bool:
        """Check if any node pair exceeds entanglement threshold"""
        for i in range(self.n_nodes):
            for j in range(i + 1, self.n_nodes):
                if self.entanglement_tensor[i][j] >= threshold:
                    return True
        return False
