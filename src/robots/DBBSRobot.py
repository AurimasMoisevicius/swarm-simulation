import random
import numpy as np
from robots.BaseRobot import BaseRobot
from Config import (
    PHASE_CHANGE_TIMER,
    PHASE_TIMER,
    DBBS_NEIGHBOR_MEMORY_DECAY,
    DBBS_NEIGHBOR_INFLUENCE
)

class DBBSRobot(BaseRobot):

    def __init__(self, H):
        super().__init__(H)

        self.phase = "EXPLORE"

        self.phase_change_timer = random.expovariate(
            1 / PHASE_CHANGE_TIMER
        )

        self.phase_timer = PHASE_TIMER

        self.neighbor_memory_decay = DBBS_NEIGHBOR_MEMORY_DECAY
        self.neighbor_influence = DBBS_NEIGHBOR_INFLUENCE

        self.neighbor_pro = np.ones(len(H)) / len(H)
        self.share_message = self.compute_message()

    def compute_message(self):
        share_message = self.pro * (self.neighbor_pro ** self.neighbor_influence)
        return self.normalize(share_message)

    def disseminate(self, robots):
        neighbors = self.get_neighbors(robots)

        if neighbors:
            chosen_robot = random.choice(neighbors)

            if hasattr(chosen_robot, "share_message"):
                share_message_m = chosen_robot.share_message.copy()

                self.neighbor_pro = (
                    self.neighbor_pro ** self.neighbor_memory_decay
                ) * share_message_m

                self.neighbor_pro = self.normalize(self.neighbor_pro)

        self.share_message = self.compute_message()
        self.phase_timer = PHASE_TIMER

    def get_robot_opinion(self):
        combined = self.pro * self.neighbor_pro
        combined = self.normalize(combined)

        idx = int(np.argmax(combined))
        return idx, float(combined[idx])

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

        self.share_message = self.compute_message()