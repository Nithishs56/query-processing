import numpy as np
import matplotlib.pyplot as plt

x, y = np.loadtxt("data/points.txt", unpack=True)
plt.plot(x, y, "o-", color="teal")
plt.xlabel("X coordinate")
plt.ylabel("Y coordinate")
plt.title("Coordinates from a text file")
plt.tight_layout()
plt.show()
