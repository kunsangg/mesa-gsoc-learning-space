import matplotlib.pyplot as plt

from model import Traffic

CARS = [5, 10, 15, 20, 25, 30]
ROBOTS = [0, 5, 10, 15, 20, 25, 30]


def average_speed(cars, robots):
    total = 0
    for run in range(20):
        world = Traffic(cars=cars, brake_chance=0.3, robots=robots, rng=run)
        for _ in range(300):
            world.step()
            total += sum(car.speed for car in world.agents) / cars
    return total / 6000


for cars in CARS:
    robots = [r for r in ROBOTS if r <= cars]
    speeds = [average_speed(cars, r) for r in robots]
    print(cars, "cars:", [round(s, 2) for s in speeds])
    plt.plot(robots, speeds, marker="o", label=f"{cars} cars")

plt.xlabel("Self-driving cars")
plt.ylabel("Average speed")
plt.title("Do robot cars help more on a busy road?")
plt.ylim(0)
plt.legend()
plt.savefig("grid.png", dpi=150)
print("Saved grid.png")