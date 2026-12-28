import sys
from math import cos, pi, sin

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from highway import HIGH, LENGTH, LOW, ROAD, TALL, Highway

RADIUS = ROAD / (2 * pi)
WIDE = 4
FACES = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]

world = Highway(passing=True, rng=1)
fig = plt.figure(figsize=(8, 6))
ax = fig.add_axes((0, 0, 1, 0.93), projection="3d")


def point(place, side, height):
    angle = 2 * pi * place / ROAD
    return (RADIUS + side) * cos(angle), (RADIUS + side) * sin(angle), height


def box(car):
    corners = [
        point(car.place + x, y, car.height + z)
        for x in (-LENGTH / 2, LENGTH / 2)
        for y in (-WIDE / 2, WIDE / 2)
        for z in (0, TALL)
    ]
    return [[corners[i] for i in face] for face in FACES]


def draw(frame):
    for _ in range(5):
        world.step()
    ax.clear()
    ax.set_axis_off()
    ax.set_xlim(-52, 52)
    ax.set_ylim(-52, 52)
    ax.set_zlim(0, 12)
    ax.set_box_aspect((1, 1, 0.4), zoom=1.35)
    ax.view_init(elev=28, azim=frame * 0.2)
    for side in (-4, 4):
        ax.plot(*zip(*[point(p, side, 0) for p in range(0, ROAD + 1, 5)]), color="gray")
    for car in world.agents:
        up = (car.height - LOW) / (HIGH - LOW)
        color = "tab:red" if car.crashed else plt.cm.cool(up)
        ax.add_collection3d(Poly3DCollection(box(car), facecolor=color, edgecolor="black", linewidth=0.4))
        ax.plot(*zip(point(car.place, 0, 0), point(car.place, 0, car.height)), color="silver")
    flying = sum(car.height > 2 for car in world.agents)
    ax.set_title(f"{flying} of {len(world.agents)} cars passing above")


movie = FuncAnimation(fig, draw, frames=600, interval=50, repeat=False)
if "save" in sys.argv:
    movie.save("highway.gif", fps=20, dpi=50)
    print("Saved highway.gif")
else:
    plt.show()