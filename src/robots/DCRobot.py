import random
import numpy as np
from robots.BaseRobot import BaseRobot
from Config import (
    PHASE_CHANGE_TIMER,
    PHASE_TIMER,
    NEIGHBOR_RANGE
)

class DCRobot(BaseRobot):

    def __init__(self, H):
        super().__init__(H)

        self.phase = "EXPLORE"

        self.phase_change_timer = random.expovariate(
            1 / PHASE_CHANGE_TIMER
        )

        self.phase_timer = PHASE_TIMER
        self.neighbor_range = NEIGHBOR_RANGE

    def disseminate(self, robots):

        neighbors = self.get_neighbors(robots)

        for r in neighbors:
            if np.max(r.pro) > np.max(self.pro):
                self.pro = r.pro.copy()
        
        self.phase_timer = PHASE_TIMER

    def update_phase(self, dt):

        self.phase_timer -= dt
        self.phase_change_timer -= dt

        if self.phase_change_timer <= 0:

            if self.phase == "EXPLORE":
                self.phase = "DISSEMINATE"
            else:
                self.phase = "EXPLORE"

            self.phase_change_timer = random.expovariate(
                1 / PHASE_CHANGE_TIMER
            )
    
    def update(self, robots=None, grid=None, dt=1/60):

        super().update(robots, grid, dt)

        self.update_phase(dt)

        if self.phase == "DISSEMINATE" and self.phase_timer <= 0:
            self.disseminate(robots)