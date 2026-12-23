import numpy as np
import matplotlib.pyplot as plt

angles = np.linspace(0, 2 * np.pi, 24, endpoint=False)
x, y = np.cos(angles), np.sin(angles)
plt.scatter(x, y, s=85, facecolors="none", edgecolors="purple")
plt.axis("equal")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Hollow markers around a circle")
plt.tight_layout()
plt.show()
