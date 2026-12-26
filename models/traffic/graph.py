import matplotlib.pyplot as plt

robots = [0, 3, 6, 9, 12, 15]
speed = [1.71, 1.84, 2.02, 2.26, 2.59, 2.99]

plt.plot(robots, speed, marker="o")
plt.xlabel("Self-driving cars (out of 15)")
plt.ylabel("Average speed")
plt.title("More self-driving cars, faster traffic")
plt.ylim(0)
plt.savefig("graph.png", dpi=150)
print("Saved graph.png")
