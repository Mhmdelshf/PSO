import random
from operator import attrgetter


class Prtcl:
    def __init__(self, id: int, posi: float, velo: float, c1: float, c2: float, w: float, *args: float) -> None:
        self.id = id
        self.posi = posi
        self.velo = velo
        self.pbest = posi
        self.gbest = posi
        self.c1 = c1
        self.c2 = c2
        self.w = w
        self.fitness = args

    def __repr__(self):
        return f"(prtcl info:, {self.id}, {self.pbest})"

    def update_fitness(self, new_fitness: float) -> None:
        self.fitness = new_fitness

    def update_pbest(self, new_pbest: float) -> None:
        self.pbest = new_pbest

    def update_gbest(self, new_gbest: float) -> None:
        self.gbest = new_gbest

    def update_velo(self) -> None:
        next_velo = self.w * self.velo + self.c1 * random.random() * (self.pbest - self.posi) + self.c2 * random.random() * (self.gbest - self.posi)
        self.velo = next_velo

    def update_posi(self) -> None:
        next_posi = self.posi + self.velo
        self.posi = next_posi

    def func(self) -> float:
        return self.posi**2

if __name__ == '__main__':

    c1 = 1.3
    c2 = 1.5
    w  = 0.7
    PSO_swarm = []

    for i in range(100):
        PSO_prtcl = Prtcl(i,random.uniform(-10, 10),random.uniform(-10, 10), c1,c2,w)
        PSO_prtcl.update_fitness(PSO_prtcl.func())
        PSO_swarm.append(PSO_prtcl)
    gbestPrtcl = min(PSO_swarm, key=attrgetter('fitness'))
    gbest = gbestPrtcl.posi

    for PSO_prtcl in PSO_swarm:
        PSO_prtcl.gbest = gbest

    for itr in range(1000):
        for PSO_prtcl in PSO_swarm:
            PSO_prtcl.update_velo()
            PSO_prtcl.update_posi()
            if PSO_prtcl.func() < PSO_prtcl.fitness:
                PSO_prtcl.pbest = PSO_prtcl.posi
                PSO_prtcl.fitness = PSO_prtcl.func()

        gbestPrtcl = min(PSO_swarm, key=attrgetter('fitness'))
        gbest = gbestPrtcl.posi
        for PSO_prtcl in PSO_swarm:
            PSO_prtcl.gbest = gbest

    print(min(PSO_swarm, key=attrgetter('fitness')))
    #print(PSO_swarm.__repr__())


