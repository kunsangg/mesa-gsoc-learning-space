import mesa

GRAVITY = 9.8
MASS = 1000
MAGNET = 9800
AIR = 2000
WIND = 250
ROAD = 300
CARS = 10
BUMPER = 3000000
DT = 0.02


class FlyingCar(mesa.Agent):
    def __init__(self, model, place):
        super().__init__(model)
        self.height = 1
        self.speed = 0
        self.place = place
        self.forward = 0
        self.crashed = False
        self.engine = self.random.uniform(4000, 6000)

    def fly(self):
        weight = -MASS * GRAVITY
        magnet = MAGNET / self.height**4
        drag = -AIR * self.speed
        self.speed += (weight + magnet + drag) / MASS * DT
        self.height += self.speed * DT

        front = max(self.gap, 1)
        back = max(self.behind.gap, 1)
        bumpers = BUMPER / back**4 - BUMPER / front**4
        push = self.engine - WIND * self.forward + bumpers
        self.forward += push / MASS * DT


class Sky(mesa.Model):
    def __init__(self, rng=None):
        super().__init__(rng=rng)
        cars = [FlyingCar(self, i * ROAD / CARS) for i in range(CARS)]
        for i, car in enumerate(cars):
            car.ahead = cars[(i + 1) % CARS]
            car.behind = cars[i - 1]

    def step(self):
        for car in self.agents:
            car.gap = (car.ahead.place - car.place) % ROAD - 4
        self.agents.do("fly")
        for car in self.agents:
            before = (car.ahead.place - car.place) % ROAD
            closing = (car.forward - car.ahead.forward) * DT
            if before - closing < 4:
                car.crashed = True
                car.forward = car.ahead.forward
        for car in self.agents:
            car.place = (car.place + car.forward * DT) % ROAD


if __name__ == "__main__":
    world = Sky()
    for step in range(6000):
        world.step()
    average = sum(car.forward for car in world.agents) / CARS * 3.6
    crashed = sum(car.crashed for car in world.agents)
    print("cars that crashed:", crashed, "of", CARS, " average speed:", round(average), "km/h")
