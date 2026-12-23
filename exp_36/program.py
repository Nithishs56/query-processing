import matplotlib.pyplot as plt

groups = {
    "A": ([151, 156, 162, 165], [48, 52, 58, 54]),
    "B": ([159, 167, 172, 176], [55, 62, 65, 69]),
    "C": ([169, 174, 179, 183], [63, 69, 72, 78])
}
for name, (height, weight) in groups.items():
    plt.scatter(height, weight, label=name, s=70)
plt.legend(title="Group")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")
plt.title("Height and weight across three groups")
plt.tight_layout()
plt.show()
