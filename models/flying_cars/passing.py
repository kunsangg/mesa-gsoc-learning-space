import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

GRAVITY = 9.8
MASS = 1000
MAGNET = 9800
AIR = 2000
DT = 0.02
LOW = 1
HIGH = 3
CLIMB = 2


class Car:
    def __init__(self, place, forward):
        self.place = place
        self.forward = forward
        self.height = LOW
        self.speed = 0
        self.target = LOW

    def fly(self, goal):
        if self.target < goal:
            self.target = min(self.target + CLIMB * DT, goal)
        else:
            self.target = max(self.target - CLIMB * DT, goal)
        power = self.target**4
        weight = -MASS * GRAVITY
        magnet = power * MAGNET / self.height**4
        drag = -AIR * self.speed
        self.speed += (weight + magnet + drag) / MASS * DT
        self.height += self.speed * DT
        self.place += self.forward * DT


slow = Car(place=40, forward=16)
fast = Car(place=0, forward=24)


def step():
    gap = slow.place - fast.place
    if -8 < gap < 20:
        fast.fly(HIGH)
    else:
        fast.fly(LOW)
    slow.fly(LOW)


fig, ax = plt.subplots(figsize=(10, 3))


def draw(frame):
    for _ in range(3):
        step()
    ax.clear()
    ax.set_xlim(slow.place - 45, slow.place + 45)
    ax.set_ylim(0, 6)
    ax.set_ylabel("Height (m)")
    ax.set_title(f"Red car: {fast.height:.1f} m high, magnet power {fast.target**4:.0f}")
    ax.add_patch(plt.Rectangle((slow.place - 2, slow.height), 4, 1.3, color="tab:blue"))
    ax.add_patch(plt.Rectangle((fast.place - 2, fast.height), 4, 1.3, color="tab:red"))


if __name__ == "__main__":
    movie = FuncAnimation(fig, draw, frames=170, interval=50, repeat=False)
    plt.show()