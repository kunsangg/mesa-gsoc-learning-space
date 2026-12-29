import mesa

GRAVITY = 9.8
MASS = 1000
MAGNET = 9800
AIR = 2000
DT = 0.02

CARS = 20
LENGTH = 4
LOW = 1
CLIMB = 4

ROCKS_START = 300
ROCKS_END = 360
ROCKS_TALL = 20
FLY_ABOVE = 10
SEE = 150
SAFE_GAP = 10


class FlyingCar(mesa.Agent):
    def __init__(self, model, place, ahead):
        super().__init__(model)
        self.place = place
        self.ahead = ahead
        self.top_speed = self.random.uniform(14, 20)
        self.forward = 0
        self.height = LOW
        self.speed = 0
        self.target = LOW
        self.crashed = False

    def gap(self):
        if self.ahead is None:
            return 1000
        return self.ahead.place - self.place - LENGTH

    def follow(self):
        # Slow down when the car ahead is close, stop at the safe gap
        wanted = min(self.top_speed, max(self.gap() - self.model.safe_gap, 0))
        change = max(-6, min(3, wanted - self.forward))
        self.forward += change * DT

    def climb(self):
        # Go up when the landslide is close, come down once it is behind
        if ROCKS_START - SEE < self.place < ROCKS_END + LENGTH:
            goal = ROCKS_TALL + FLY_ABOVE
        else:
            goal = LOW
        if self.target < goal:
            self.target = min(self.target + CLIMB * DT, goal)
        else:
            self.target = max(self.target - CLIMB * DT, goal)
        self.power = self.target**4
        weight = -MASS * GRAVITY
        magnet = self.power * MAGNET / self.height**4
        drag = -AIR * self.speed
        self.speed += (weight + magnet + drag) / MASS * DT

    def move(self):
        self.place += self.forward * DT
        self.height += self.speed * DT


class Landslide(mesa.Model):
    def __init__(self, safe_gap=SAFE_GAP, rng=None):
        super().__init__(rng=rng)
        self.safe_gap = safe_gap
        self.seconds = 0
        self.smallest_gap = 1000
        self.most_power = 0
        self.cars = []
        for i in range(CARS):
            ahead = self.cars[-1] if self.cars else None
            self.cars.append(FlyingCar(self, -i * 15, ahead))

    def step(self):
        self.agents.do("follow")
        self.agents.do("climb")
        self.agents.do("move")
        self.seconds += DT
        for car in self.cars:
            self.smallest_gap = min(self.smallest_gap, car.gap())
            self.most_power = max(self.most_power, car.power)
            over_rocks = ROCKS_START - LENGTH / 2 < car.place < ROCKS_END + LENGTH / 2
            if car.gap() < 0 or (over_rocks and car.height < ROCKS_TALL):
                car.crashed = True

    def crossed(self):
        return sum(car.place > ROCKS_END + LENGTH for car in self.cars)


if __name__ == "__main__":
    world = Landslide(rng=1)
    while world.crossed() < CARS and world.seconds < 300:
        world.step()
    print("cars that crossed:", world.crossed(), "of", CARS)
    print("cars that crashed:", sum(car.crashed for car in world.cars))
    print("time for everyone:", round(world.seconds), "seconds")
    print("smallest gap:", round(world.smallest_gap, 1), "m")
    print("most magnet power:", f"{world.most_power:,.0f}", "times normal")
