#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

def kl_divergence(p, q):
    """
    Compute KL divergence D_KL(p || q) using log base 2.
    """
    p = np.array(p, dtype=float)
    q = np.array(q, dtype=float)

    mask = p > 0
    return np.sum(p[mask] * np.log2(p[mask] / q[mask]))

# Future states: 00, 01, 10, 11
states = ["00", "01", "10", "11"]

couplings = np.linspace(0.5, 1.0, 51)
phis = []

for c in couplings:
    # Whole-system effect repertoire.
    # c = 0.5: almost independent / uniform distribution
    # c = 1.0: strongly coupled distribution
    p_whole = np.array([
        c / 2,
        (1 - c) / 2,
        (1 - c) / 2,
        c / 2
    ])

    # Partitioned repertoire.
    # After cutting the system, each unit is treated independently.
    q_partitioned = np.array([0.25, 0.25, 0.25, 0.25])

    phi = kl_divergence(p_whole, q_partitioned)
    phis.append(phi)

plt.figure(figsize=(8, 5))
plt.plot(couplings, phis, marker="o", markersize=3)
plt.xlabel("Coupling strength")
plt.ylabel("Integrated information φ (bits)")
plt.title("A Toy IIT Example: Coupling Strength and Integrated Information")
plt.grid(True)
plt.tight_layout()

plt.savefig("iit_coupling_plot.png", dpi=300)
plt.show()