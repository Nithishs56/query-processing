import matplotlib.pyplot as plt

languages = ["Python", "Java", "C++", "C", "R"]
votes = [38, 25, 18, 12, 7]
plt.barh(languages, votes, color="teal")
plt.xlabel("Sample votes")
plt.ylabel("Language")
plt.title("Language popularity in horizontal bars")
plt.tight_layout()
plt.show()
