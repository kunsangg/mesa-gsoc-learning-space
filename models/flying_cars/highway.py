import mesa

GRAVITY = 9.8
MASS = 1000
MAGNET = 9800
AIR = 2000
WIND = 250
BUMPER = 3000000
ROAD = 300
CARS = 10
LOW = 1
HIGH = 3
CLIMB = 2
LENGTH = 4
TALL = 1.3
DT = 0.02


class FlyingCar(mesa.Agent):
    def __init__(self, model, place):
        super().__init__(model)
        self.place = place
        self.forward = 0
        self.height = LOW
        self.speed = 0
        self.target = LOW
        self.goal = LOW
        self.crashed = False
        self.engine = self.random.uniform(4000, 6000)

    def gap_to(self, other):
        # Plus means the other car is ahead, minus means it is behind
        return (other.place - self.place + ROAD / 2) % ROAD - ROAD / 2

    def think(self):
        others = [car for car in self.model.agents if car is not self]
        low = [car for car in others if car.goal == LOW]
        high = [car for car in others if car.goal == HIGH]
        if self.goal == LOW:
            slow_car = any(0 < self.gap_to(c) < 20 and c.engine < self.engine for c in low)
            space_above = all(abs(self.gap_to(c)) > 12 for c in high)
            if self.model.passing and slow_car and space_above:
                self.goal = HIGH
        elif all(not -8 < self.gap_to(c) < 20 for c in low):
            self.goal = LOW

    def fly(self):
        if self.target < self.goal:
            self.target = min(self.target + CLIMB * DT, self.goal)
        else:
            self.target = max(self.target - CLIMB * DT, self.goal)
        power = self.target**4
        weight = -MASS * GRAVITY
        magnet = power * MAGNET / self.height**4
        drag = -AIR * self.speed
        self.speed += (weight + magnet + drag) / MASS * DT

        bumpers = 0
        for car in self.model.agents:
            gap = self.gap_to(car)
            if car is not self and abs(car.height - self.height) < TALL:
                push = BUMPER / max(abs(gap) - LENGTH, 1) ** 4
                bumpers += -push if gap > 0 else push
        self.forward += (self.engine - WIND * self.forward + bumpers) / MASS * DT

    def move(self):
        self.height += self.speed * DT
        self.place = (self.place + self.forward * DT) % ROAD


class Highway(mesa.Model):
    def __init__(self, passing, rng=None):
        super().__init__(rng=rng)
        self.passing = passing
        for i in range(CARS):
            FlyingCar(self, i * ROAD / CARS)

    def step(self):
        self.agents.do("think")
        self.agents.do("fly")
        self.agents.do("move")
        for car in self.agents:
            for other in self.agents:
                if other is not car and abs(car.gap_to(other)) < LENGTH:
                    if abs(other.height - car.height) < TALL:
                        car.crashed = True


if __name__ == "__main__":
    for passing in [False, True]:
        world = Highway(passing, rng=1)
        for step in range(6000):
            world.step()
        speeds = sorted(car.forward * 3.6 for car in world.agents)
        crashed = sum(car.crashed for car in world.agents)
        print("Passing:", passing)
        print("  crashed:", crashed, "of", CARS)
        print("  slowest:", round(speeds[0]), "km/h, fastest:", round(speeds[-1]), "km/h")
        print("  average:", round(sum(speeds) / CARS), "km/h")