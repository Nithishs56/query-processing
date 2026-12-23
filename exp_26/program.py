import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 120)
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
axes[0].plot(x, np.sin(x), color="teal")
axes[1].plot(x, np.cos(x), color="purple")
for ax, title in zip(axes, ["Sine", "Cosine"]):
    ax.set(title=title, xlabel="Radians", ylabel="Value")
    ax.grid(alpha=0.25)
plt.tight_layout()
plt.show()
