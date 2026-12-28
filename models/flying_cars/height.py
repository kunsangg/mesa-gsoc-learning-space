GRAVITY = 9.8
MASS = 1000
MAGNET = 9800
AIR = 2000
DT = 0.02


def fly(power):
    height = 1
    speed = 0
    for step in range(1000):
        weight = -MASS * GRAVITY
        magnet = power * MAGNET / height**4
        drag = -AIR * speed
        speed += (weight + magnet + drag) / MASS * DT
        height += speed * DT
    return height


for power in [1, 2, 4, 8, 16]:
    print("power", power, "-> floats at", round(fly(power), 2), "m")