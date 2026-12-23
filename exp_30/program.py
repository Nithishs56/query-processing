import matplotlib.pyplot as plt

groups = ["A", "B", "C", "D"]
first = [20, 28, 23, 25]
second = [15, 12, 22, 18]
plt.bar(groups, first, yerr=[2, 3, 2, 1], capsize=5, label="First")
plt.bar(groups, second, bottom=first, yerr=[1, 2, 3, 2],
        capsize=5, label="Second")
plt.legend()
plt.xlabel("Group")
plt.ylabel("Units")
plt.title("Stacked bars with error bars")
plt.tight_layout()
plt.show()
