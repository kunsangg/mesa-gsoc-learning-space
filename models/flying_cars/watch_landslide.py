import sys

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from landslide import CARS, LENGTH, ROCKS_END, ROCKS_START, ROCKS_TALL, Landslide

world = Landslide(rng=1)
fig, ax = plt.subplots(figsize=(11, 4))
middle = (ROCKS_START + ROCKS_END) / 2


def draw(frame):
    for _ in range(10):
        world.step()
    ax.clear()
    ax.set_xlim(100, 560)
    ax.set_ylim(0, 45)
    ax.set_xlabel("Road (m)")
    ax.set_ylabel("Height (m)")
    ax.fill([ROCKS_START, middle - 12, middle + 12, ROCKS_END], [0, ROCKS_TALL, ROCKS_TALL, 0], color="saddlebrown")
    for car in world.cars:
        color = "red" if car.crashed else "tab:blue"
        ax.add_patch(plt.Rectangle((car.place - LENGTH / 2, car.height), LENGTH, 1.3, color=color))
    ax.set_title(f"{world.crossed()} of {CARS} cars crossed the landslide in {world.seconds:.0f} seconds")


movie = FuncAnimation(fig, draw, frames=350, interval=50, repeat=False)
if "save" in sys.argv:
    movie.save("landslide.gif", fps=20, dpi=60)
    print("Saved landslide.gif")
else:
    plt.show()
