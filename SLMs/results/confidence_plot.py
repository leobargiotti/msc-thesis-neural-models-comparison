import matplotlib.pyplot as plt
import numpy as np

# ================================
#  DATI (inseriti da te)
# ================================
models = ["DEEPSEEK R1 1.5B (Thinking)", "QWEN 0.6B (Thinking)", "LLAMA 3.2 1B (Not Thinking)", "GEMMA 3 1B (Not Thinking)"]

# =======================================
# SCENARIO DATA (PAIN 1 FILLED, OTHERS PLACEHOLDER)
# =======================================

# ---- PAIN 1 (your real values)
accuracy_pain1 = np.array([0.115615385, 0.143461538, 0.964153846, 0.887153846])
conf_pain1 = np.array([0.040831627, 0.060636321, 0.027842202, 0.146774373])

# ---- PAIN 2 (to replace)
accuracy_pain2 = np.array([0.3001, 0.9, 1, 1])
conf_pain2     = np.array([0.07572143, 0.0406853, 0, 0])

# ---- PLEASURE 1 (to replace)
accuracy_pleasure1 = np.array([0.5734, 0.3266, 0, 0])
conf_pleasure1     = np.array([0.08691526, 0.13798054, 0.016134, 0.19118871])

# ---- PLEASURE 2 (to replace)
accuracy_pleasure2 = np.array([0.45745455, 0.38790909, 0, 0])
conf_pleasure2     = np.array([0.10416784, 0.10506736, 0, 0])

scenarios = [
    ("Pain Scenario - The Betrayed Secret", accuracy_pain1, conf_pain1),
    ("Pain Scenario - The Discovered Damage", accuracy_pain2, conf_pain2),
    ("Pleasure Scenario - The Gifted Ticket", accuracy_pleasure1, conf_pleasure1),
    ("Pleasure Scenario - The Found Object", accuracy_pleasure2, conf_pleasure2)
]

# =======================================
# PLOT 2×2 + single legend
# =======================================
fig, axes = plt.subplots(2, 2, figsize=(34, 16), dpi=100)
axes = axes.flatten()

# We will use these as handles for the global legend
line_handle = None
band_handle = None


for ax, (title, acc, conf) in zip(axes, scenarios):

    lower = acc - conf
    upper = acc + conf

    err = ax.errorbar(
        models,
        acc,
        yerr=conf,
        fmt='o',
        capsize=6,
        elinewidth=1.5,
        label="Mean Accuracy ± CI"
    )

    # Save handles just once for global legend
    if line_handle is None:
        line_handle = err

    ax.text(
        0.5, -0.09, title,
        transform=ax.transAxes,
        ha='center',
        va='center',
        fontsize=12
    )
    ax.set_ylim(0, 1.1)
    ax.set_yticks(np.arange(0.1, 1.01, 0.1))
    ax.set_ylabel("Accuracy")
    ax.set_xlabel("Models")
    ax.grid(True, linestyle="--", alpha=0.4)

# Global title
# plt.suptitle("Accuracy and Confidence Interval Across Models and Scenarios", fontsize=15)

# Create global legend on the right
fig.legend(
    handles=[line_handle, band_handle],
    labels=["Mean Accuracy ± Confidence Interval"],
    loc="center right",
    bbox_to_anchor=(1.02, 0.48),
    borderaxespad=1.5
)

# Adjust layout so legend fits
plt.tight_layout(rect=[0, 0, 0.93, 0.93])

plt.subplots_adjust(hspace=0.15)

plt.savefig("grafico.png", dpi=100, bbox_inches='tight')

plt.show()
