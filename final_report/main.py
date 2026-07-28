#!/usr/bin/env python3
"""
Information as useful uncertainty reduction under noise and privacy masking.

This script generates figures for the final assignment of Introduction to
Applied Mathematics and Computation B.

Run:
    python main.py

Outputs:
    figures/mutual_information_vs_reliability.png
    figures/privacy_tradeoff_heatmap.png
    figures/posterior_example.png
    results_summary.txt
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

STATES = ["normal", "door_open", "window_open", "person_present"]


def entropy(p: np.ndarray) -> float:
    """Shannon entropy H(p) in bits."""
    p = np.asarray(p, dtype=float)
    mask = p > 0
    return float(-np.sum(p[mask] * np.log2(p[mask])))


def channel_matrix(num_states: int, reliability: float) -> np.ndarray:
    """
    Construct a symmetric noisy observation channel P(Y=y | M=m).

    reliability = 1.0: the sensor is always correct.
    reliability = 1/num_states: the output is effectively uniform and uninformative.
    """
    if not (0.0 <= reliability <= 1.0):
        raise ValueError("reliability must be between 0 and 1")
    if num_states < 2:
        raise ValueError("num_states must be at least 2")

    off_diag = (1.0 - reliability) / (num_states - 1)
    channel = np.full((num_states, num_states), off_diag, dtype=float)
    np.fill_diagonal(channel, reliability)
    return channel


def apply_privacy_mask(channel: np.ndarray, mask_rate: float) -> np.ndarray:
    """
    Privacy masking channel.

    With probability mask_rate, the published signal is replaced by a uniform
    random label. With probability 1-mask_rate, the original noisy sensor output
    is published.
    """
    if not (0.0 <= mask_rate <= 1.0):
        raise ValueError("mask_rate must be between 0 and 1")
    num_states = channel.shape[0]
    uniform_channel = np.full_like(channel, 1.0 / num_states)
    return (1.0 - mask_rate) * channel + mask_rate * uniform_channel


def joint_distribution(prior: np.ndarray, channel: np.ndarray) -> np.ndarray:
    """Joint distribution P(M=m, Y=y) = P(M=m)P(Y=y|M=m)."""
    return prior[:, None] * channel


def mutual_information(prior: np.ndarray, channel: np.ndarray) -> float:
    """Mutual information I(M;Y) in bits."""
    joint = joint_distribution(prior, channel)
    p_m = prior
    p_y = joint.sum(axis=0)

    info = 0.0
    for i in range(joint.shape[0]):
        for j in range(joint.shape[1]):
            if joint[i, j] > 0 and p_m[i] > 0 and p_y[j] > 0:
                info += joint[i, j] * np.log2(joint[i, j] / (p_m[i] * p_y[j]))
    return float(info)


def posterior(prior: np.ndarray, channel: np.ndarray, observed_index: int) -> np.ndarray:
    """Bayesian posterior P(M=m | Y=observed_index)."""
    joint = joint_distribution(prior, channel)
    evidence = joint[:, observed_index].sum()
    if evidence == 0:
        raise ValueError("Observation has zero probability")
    return joint[:, observed_index] / evidence


def plot_mutual_information_vs_reliability(prior: np.ndarray, outdir: Path) -> None:
    n = len(prior)
    reliabilities = np.linspace(1.0 / n, 1.0, 100)
    infos = [mutual_information(prior, channel_matrix(n, r)) for r in reliabilities]

    plt.figure(figsize=(8, 5))
    plt.plot(reliabilities, infos, linewidth=2)
    plt.xlabel("Sensor reliability")
    plt.ylabel("Information I(M;Y) [bits]")
    plt.title("Information as Reduction of Uncertainty")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(outdir / "mutual_information_vs_reliability.png", dpi=300)
    plt.close()


def plot_privacy_tradeoff_heatmap(prior: np.ndarray, outdir: Path) -> None:
    n = len(prior)
    reliabilities = np.linspace(1.0 / n, 1.0, 80)
    mask_rates = np.linspace(0.0, 1.0, 80)
    grid = np.zeros((len(mask_rates), len(reliabilities)))

    for i, mask_rate in enumerate(mask_rates):
        for j, reliability in enumerate(reliabilities):
            base_channel = channel_matrix(n, reliability)
            private_channel = apply_privacy_mask(base_channel, mask_rate)
            grid[i, j] = mutual_information(prior, private_channel)

    plt.figure(figsize=(8, 5.8))
    im = plt.imshow(
        grid,
        origin="lower",
        aspect="auto",
        extent=[reliabilities[0], reliabilities[-1], mask_rates[0], mask_rates[-1]],
    )
    plt.colorbar(im, label="Information / leakage I(M;C) [bits]")
    plt.xlabel("Sensor reliability")
    plt.ylabel("Privacy masking rate")
    plt.title("Trade-off: Useful Observation vs. Privacy Masking")
    plt.tight_layout()
    plt.savefig(outdir / "privacy_tradeoff_heatmap.png", dpi=300)
    plt.close()


def plot_posterior_example(prior: np.ndarray, outdir: Path) -> None:
    n = len(prior)
    reliability = 0.85
    channel = channel_matrix(n, reliability)
    observed = STATES.index("door_open")
    post = posterior(prior, channel, observed)

    x = np.arange(n)
    width = 0.38

    plt.figure(figsize=(9, 5))
    plt.bar(x - width / 2, prior, width, label="Before observation: P(M)")
    plt.bar(x + width / 2, post, width, label="After observing: Y = door_open")
    plt.xticks(x, STATES, rotation=20)
    plt.ylabel("Probability")
    plt.title("Observation Changes the Posterior Distribution")
    plt.legend()
    plt.tight_layout()
    plt.savefig(outdir / "posterior_example.png", dpi=300)
    plt.close()


def write_summary(prior: np.ndarray, outdir: Path) -> None:
    n = len(prior)
    h_prior = entropy(prior)
    reliability_low = 1.0 / n
    reliability_high = 0.90
    no_info = mutual_information(prior, channel_matrix(n, reliability_low))
    high_info = mutual_information(prior, channel_matrix(n, reliability_high))

    base = channel_matrix(n, reliability_high)
    masked = apply_privacy_mask(base, mask_rate=1.0)
    perfect_mask_info = mutual_information(prior, masked)

    summary = f"""Results summary\n===============\n\nStates: {', '.join(STATES)}\nPrior entropy H(M): {h_prior:.4f} bits\n\nCase 1: reliability = {reliability_low:.2f}\nI(M;Y) = {no_info:.4f} bits\nInterpretation: the observation is almost uninformative.\n\nCase 2: reliability = {reliability_high:.2f}\nI(M;Y) = {high_info:.4f} bits\nInterpretation: the observation strongly reduces uncertainty.\n\nCase 3: reliability = {reliability_high:.2f}, privacy masking rate = 1.00\nI(M;C) = {perfect_mask_info:.4f} bits\nInterpretation: the published signal is independent of the message-like state.\n"""
    (outdir.parent / "results_summary.txt").write_text(summary, encoding="utf-8")


def main() -> None:
    outdir = Path("figures")
    outdir.mkdir(exist_ok=True)

    # Prior distribution over four possible states.
    # It is intentionally non-uniform: normal is common, emergencies are rarer.
    prior = np.array([0.55, 0.20, 0.15, 0.10], dtype=float)

    plot_mutual_information_vs_reliability(prior, outdir)
    plot_privacy_tradeoff_heatmap(prior, outdir)
    plot_posterior_example(prior, outdir)
    write_summary(prior, outdir)

    print("Done. Generated figures in ./figures and results_summary.txt")


if __name__ == "__main__":
    main()
