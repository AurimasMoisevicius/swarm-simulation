import numpy as np
from robots.BaseRobot import BaseRobot
from Config import BYZANTINE_HYPOTHESIS

class ByzantineRobot(BaseRobot):

    def __init__(self, H):
        super().__init__(H)

        self.pro = np.zeros(len(H))
        self.pro[BYZANTINE_HYPOTHESIS] = 1.0
        self.is_byzantine = True

    def update(self, robots=None, grid=None, dt=1/60):
        super().update(robots, grid, dt)

        self.pro = np.zeros(len(self.H))
        self.pro[BYZANTINE_HYPOTHESIS] = 1.0