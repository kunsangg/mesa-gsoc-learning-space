import mesa


class Person(mesa.Agent):
    def __init__(self, model):
        super().__init__(model)
        self.money = 1

    def give(self):
        if self.money > 0:
            other = self.random.choice(list(self.model.agents))
            other.money += 1
            self.money -= 1


class MoneyModel(mesa.Model):
    def __init__(self, n):
        super().__init__()
        for _ in range(n):
            Person(self)

    def step(self):
        self.agents.shuffle_do("give")


world = MoneyModel(100)
for _ in range(100):
    world.step()

print(sorted(person.money for person in world.agents))