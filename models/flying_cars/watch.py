import math
import sys

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

import model

# The same 10 cars twice: once with magnets, once without
SIDES = [("Magnets ON", 3000000), ("Magnets OFF", 0)]
worlds = [model.Sky(rng=1) for _ in SIDES]

fig, axes = plt.subplots(1, 2, figsize=(11, 6))
dots = []
for ax, (title, _) in zip(axes, SIDES):
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, linewidth=16, color="lightgray"))
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=16)
    dots.append(ax.scatter([0] * model.CARS, [0] * model.CARS, s=110, zorder=3))
labels = [ax.text(0, 0, "", ha="center", va="center", fontsize=13) for ax in axes]


def draw(frame):
    for world, (_, bumper), dot, label in zip(worlds, SIDES, dots, labels):
        model.BUMPER = bumper
        for _ in range(10):
            world.step()
        cars = list(world.agents)
        angles = [2 * math.pi * car.place / model.ROAD for car in cars]
        dot.set_offsets([(math.sin(a), math.cos(a)) for a in angles])
        dot.set_color(["red" if car.crashed else "tab:blue" for car in cars])
        crashed = sum(car.crashed for car in cars)
        speed = sum(car.forward for car in cars) / len(cars) * 3.6
        label.set_text(f"{crashed} crashed\n{speed:.0f} km/h")
    return [*dots, *labels]


movie = FuncAnimation(fig, draw, frames=450, interval=50, repeat=False)
if "save" in sys.argv:
    movie.save("flying_cars.gif", fps=20, dpi=60)
    print("Saved flying_cars.gif")
else:
    plt.show()
