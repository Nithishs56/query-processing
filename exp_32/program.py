import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6, 7, 8]
y = [4, 8, 5, 12, 9, 15, 12, 18]
plt.scatter(x, y, s=120, facecolors="none", edgecolors="teal")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Scatter plot with empty circles")
plt.tight_layout()
plt.show()
