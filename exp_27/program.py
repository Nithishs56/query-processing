import matplotlib.pyplot as plt

languages = ["Python", "Java", "C++", "C", "R"]
votes = [38, 25, 18, 12, 7]
plt.bar(languages, votes)
plt.xlabel("Language")
plt.ylabel("Sample votes")
plt.title("Programming language popularity")
plt.tight_layout()
plt.show()
