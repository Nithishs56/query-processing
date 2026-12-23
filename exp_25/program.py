import matplotlib.pyplot as plt

rounds = [1, 2, 3, 4, 5]
plt.plot(rounds, [3, 5, 4, 8, 9], "o-", color="teal", label="Team A")
plt.plot(rounds, [2, 4, 7, 6, 8], "s--", color="purple", label="Team B")
plt.xticks(rounds)
plt.legend()
plt.xlabel("Round")
plt.ylabel("Points")
plt.title("Two teams across five rounds")
plt.tight_layout()
plt.show()
