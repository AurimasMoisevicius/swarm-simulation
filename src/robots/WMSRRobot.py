import random
import numpy as np
from robots.BaseRobot import BaseRobot
from Config import (
    PHASE_CHANGE_TIMER,
    PHASE_TIMER,
    NEIGHBOR_RANGE,
    WMSR_F
)


class WMSRRobot(BaseRobot):

    def __init__(self, H):
        super().__init__(H)

        self.phase = "EXPLORE"

        self.phase_change_timer = random.expovariate(
            1 / PHASE_CHANGE_TIMER
        )

        self.phase_timer = PHASE_TIMER
        self.neighbor_range = NEIGHBOR_RANGE

        self.F = WMSR_F

        self.received_values = []

    def collect_neighbor_values(self, robots):
        neighbors = self.get_neighbors(robots)

        for r in neighbors:
            self.received_values.append(r.pro.copy())

        self.phase_timer = PHASE_TIMER

    def apply_wmsr(self):
        if not self.received_values:
            return

        all_vectors = [self.pro.copy()] + self.received_values
        all_vectors = np.array(all_vectors)

        new_pro = np.zeros_like(self.pro)

        for i in range(len(self.pro)):
            values = list(all_vectors[:, i])
            values.sort()

            if len(values) > 2 * self.F:
                values = values[self.F : len(values) - self.F]

            new_pro[i] = np.mean(values)

        self.pro = self.normalize(new_pro)

    def update_phase(self, dt):
        self.phase_timer -= dt
        self.phase_change_timer -= dt

        if self.phase_change_timer <= 0:

            if self.phase == "EXPLORE":
                self.phase = "DISSEMINATE"
                self.received_values = []

            else:
                self.apply_wmsr()
                self.phase = "EXPLORE"

            self.phase_change_timer = random.expovariate(
                1 / PHASE_CHANGE_TIMER
            )

    def update(self, robots=None, grid=None, dt=1/60):
        super().update(robots, grid, dt)

        self.update_phase(dt)

        if self.phase == "DISSEMINATE" and self.phase_timer <= 0:
            self.collect_neighbor_values(robots)