import sys

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from launch import CARS, LANDING, LENGTH, RAMP, ROCKS_END, ROCKS_START, ROCKS_TALL, TAKE_OFF, Launch, road

world = Launch(rng=1)
fig, ax = plt.subplots(figsize=(11, 4))
ramp_up = [TAKE_OFF - RAMP + i for i in range(1, RAMP + 1)]
ramp_down = [LANDING + i for i in range(RAMP + 1)]


def draw(frame):
    for _ in range(10):
        world.step()
    ax.clear()
    ax.set_xlim(100, 560)
    ax.set_ylim(0, 45)
    ax.set_xlabel("Road (m)")
    ax.set_ylabel("Height (m)")
    ax.fill(
        [ROCKS_START, ROCKS_START + 18, ROCKS_END - 18, ROCKS_END],
        [0, ROCKS_TALL, ROCKS_TALL, 0],
        color="saddlebrown",
    )
    for ramp in (ramp_up, ramp_down):
        ax.fill_between(ramp, [road(x) for x in ramp], color="lightgray")
    for car in world.cars:
        color = "red" if car.crashed else "magenta" if car.flying else "tab:blue"
        ax.add_patch(plt.Rectangle((car.place - LENGTH / 2, car.height), LENGTH, 1.3, color=color))
    ax.set_title(f"{world.crossed()} of {CARS} cars crossed the landslide in {world.seconds:.0f} seconds")


movie = FuncAnimation(fig, draw, frames=650, interval=50, repeat=False)
if "save" in sys.argv:
    movie.save("launch.gif", fps=20, dpi=60)
    print("Saved launch.gif")
else:
    plt.show()
