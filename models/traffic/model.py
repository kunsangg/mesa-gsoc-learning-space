import mesa

ROAD = 60
MAX_SPEED = 5


class Car(mesa.Agent):
    def __init__(self, model, position, robot):
        super().__init__(model)
        self.position = position
        self.speed = 0
        self.robot = robot

    def choose_speed(self):
        gap = 0
        while gap < MAX_SPEED and (self.position + gap + 1) % ROAD not in self.model.taken:
            gap += 1
        self.speed = min(self.speed + 1, MAX_SPEED, gap)
        if not self.robot and self.speed > 0 and self.random.random() < self.model.brake_chance:
            self.speed -= 1

    def move(self):
        self.position = (self.position + self.speed) % ROAD


class Traffic(mesa.Model):
    def __init__(self, cars, brake_chance, robots, rng=None):
        super().__init__(rng=rng)
        self.brake_chance = brake_chance
        robot_spots = self.random.sample(range(cars), robots)
        for i in range(cars):
            Car(self, i * ROAD // cars, i in robot_spots)

    def step(self):
        self.taken = {car.position for car in self.agents}
        self.agents.do("choose_speed")
        self.agents.do("move")

    def draw(self):
        road = ["."] * ROAD
        for car in self.agents:
            road[car.position] = str(car.speed)
        print("".join(road))


if __name__ == "__main__":
    for robots in [0, 3, 6, 9, 12, 15]:
        total = 0
        for run in range(20):
            world = Traffic(cars=15, brake_chance=0.3, robots=robots, rng=run)
            for _ in range(300):
                world.step()
                total += sum(car.speed for car in world.agents) / 15
        print(robots, "robots: average speed", round(total / 6000, 2))