import matplotlib.pyplot as plt

minutes = [0, 5, 10, 15, 20]
distance = [0, 1, 3, 4, 7]
plt.plot(minutes, distance, marker="o")
plt.grid(alpha=0.25)
plt.xlabel("Time (minutes)")
plt.ylabel("Distance (km)")
plt.title("Distance over time")
plt.tight_layout()
plt.show()
