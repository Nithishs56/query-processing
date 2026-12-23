import matplotlib.pyplot as plt

math = [55, 63, 71, 74, 76, 81, 85, 91, 96]
science = [61, 59, 75, 69, 82, 78, 89, 92, 90]
plt.scatter(math, science, color="teal", s=80)
plt.xlabel("Mathematics (out of 100)")
plt.ylabel("Science (out of 100)")
plt.title("Mathematics versus science scores")
plt.tight_layout()
plt.show()
