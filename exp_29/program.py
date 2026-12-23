import matplotlib.pyplot as plt

languages = ["Python", "Java", "C++", "C", "R"]
votes = [38, 25, 18, 12, 7]
colors = ["teal", "coral", "slateblue", "goldenrod", "steelblue"]
plt.bar(languages, votes, color=colors)
plt.xlabel("Language")
plt.ylabel("Sample votes")
plt.title("A different color for each language")
plt.tight_layout()
plt.show()
