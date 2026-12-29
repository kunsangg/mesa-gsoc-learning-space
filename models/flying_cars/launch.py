import math

import mesa

GRAVITY = 9.8
MASS = 1000
WIND = 5
DT = 0.02

CARS = 20
LENGTH = 4
SAFE_GAP = 10

ROCKS_START = 300
ROCKS_END = 360
ROCKS_TALL = 20

RAMP = 42
CURVE = 120
TAKE_OFF = ROCKS_START - 3
LANDING = ROCKS_END + 3
BOOST_START = TAKE_OFF - RAMP - 120
WAIT_UNTIL = 200
BOOST_SPEED = 31
BOOST = 5


def road(place):
    # Height of the road: a curved ramp up, a gap over the rocks, a ramp down
    if TAKE_OFF - RAMP < place <= TAKE_OFF:
        return (place - TAKE_OFF + RAMP) ** 2 / CURVE
    if LANDING <= place < LANDING + RAMP:
        return (LANDING + RAMP - place) ** 2 / CURVE
    return 0


def slope(place):
    if TAKE_OFF - RAMP < place < LANDING:
        return 2 * min(place - TAKE_OFF + RAMP, RAMP) / CURVE
    if LANDING <= place < LANDING + RAMP:
        return -2 * (LANDING + RAMP - place) / CURVE
    return 0


class LaunchCar(mesa.Agent):
    def __init__(self, model, place, ahead):
        super().__init__(model)
        self.place = place
        self.ahead = ahead
        self.height = 1
        self.top_speed = self.random.uniform(14, 20)
        self.speed = 0
        self.up = 0
        self.flying = False
        self.crashed = False

    def gap(self):
        return self.ahead.place - self.place - LENGTH if self.ahead else 1000

    def drive(self):
        lane_clear = self.ahead is None or self.ahead.place > self.model.wait_until
        if BOOST_START <= self.place <= TAKE_OFF:
            wanted, push = BOOST_SPEED, BOOST
        else:
            wanted, push = min(self.top_speed, max(self.gap() - SAFE_GAP, 0)), 3
            if self.place < BOOST_START and not lane_clear:
                room = max(BOOST_START - 1 - self.place, 0)
                # The fastest speed that still lets the car stop at the line
                wanted = min(wanted, math.sqrt(6 * room))
        change = max(-6, min(push, 4 * (wanted - self.speed)))
        angle = math.atan(slope(self.place))
        # On the ramp up, gravity slows the car down
        if TAKE_OFF - RAMP < self.place <= TAKE_OFF:
            change -= GRAVITY * math.sin(angle)
        self.speed += change * DT
        self.place += self.speed * math.cos(angle) * DT
        self.height = road(self.place) + 1
        if TAKE_OFF < self.place < LANDING:
            self.flying = True
            self.up = self.speed * math.sin(angle)
            self.speed = self.speed * math.cos(angle)
            self.height = RAMP**2 / CURVE + 1

    def fly(self):
        # No magnet here: only gravity and air
        total = math.hypot(self.speed, self.up)
        self.speed -= WIND * total * self.speed / MASS * DT
        self.up -= (GRAVITY + WIND * total * self.up / MASS) * DT
        self.place += self.speed * DT
        self.height += self.up * DT
        if ROCKS_START - 2 < self.place < ROCKS_END + 2:
            edge = min(self.place - ROCKS_START, ROCKS_END - self.place)
            rocks = min(ROCKS_TALL, max(edge + 2, 0) * ROCKS_TALL / 18)
            self.model.closest = min(self.model.closest, self.height - rocks)
            if self.height < rocks:
                self.crashed = True
        if self.height <= road(self.place) + 1:
            angle = math.atan(slope(self.place))
            hit = self.speed * math.sin(angle) - self.up * math.cos(angle)
            self.model.hardest_landing = max(self.model.hardest_landing, hit)
            if self.place < LANDING:
                self.crashed = True
            self.speed = self.speed * math.cos(angle) + self.up * math.sin(angle)
            self.height = road(self.place) + 1
            self.flying = False

    def step(self):
        if self.flying:
            self.fly()
        else:
            self.drive()


class Launch(mesa.Model):
    def __init__(self, wait_until=WAIT_UNTIL, rng=None):
        super().__init__(rng=rng)
        self.wait_until = wait_until
        self.seconds = 0
        self.closest = 1000
        self.hardest_landing = 0
        self.highest = 0
        self.cars = []
        for i in range(CARS):
            ahead = self.cars[-1] if self.cars else None
            self.cars.append(LaunchCar(self, -i * 15, ahead))

    def step(self):
        self.agents.do("step")
        self.seconds += DT
        for car in self.cars:
            self.highest = max(self.highest, car.height)
            if car.gap() < 0:
                car.crashed = True

    def crossed(self):
        return sum(car.place > LANDING + RAMP for car in self.cars)


if __name__ == "__main__":
    world = Launch(rng=1)
    while world.crossed() < CARS and world.seconds < 600:
        world.step()
    print("cars that crossed:", world.crossed(), "of", CARS)
    print("cars that crashed:", sum(car.crashed for car in world.cars))
    print("time for everyone:", round(world.seconds), "seconds")
    print("highest point:", round(world.highest, 1), "m")
    print("closest to the rocks:", round(world.closest, 1), "m")
    print("hardest landing:", round(world.hardest_landing, 1), "m/s")
