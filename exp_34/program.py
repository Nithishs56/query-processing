import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(34)
x, y = rng.random((2, 45))
sizes = rng.uniform(20, 750, 45)
plt.scatter(x, y, s=sizes, c=sizes, cmap="viridis", alpha=0.65)
plt.colorbar(label="Marker area (points squared)")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Random bubbles with variable sizes")
plt.tight_layout()
plt.show()
