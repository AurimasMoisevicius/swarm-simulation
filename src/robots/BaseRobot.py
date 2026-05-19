import random
import math
import numpy as np
from Config import GRID_SIZE, SPEED, A_MEAN_TIME, B_MAX_TIME, SENSOR_RANGE, BELIEF_TIMER

class BaseRobot:
    def __init__(self, H):

        self.x = random.uniform(0, GRID_SIZE - 1)
        self.y = random.uniform(0, GRID_SIZE - 1)

        self.angle = random.uniform(0, 360)

        self.state = "A"
        self.timer = int(random.expovariate(1 / A_MEAN_TIME))
        self.belief_timer = BELIEF_TIMER

        self.H = H
        self.pro = np.ones(len(H)) / len(H)

        self.sensor_range = SENSOR_RANGE
        self.is_byzantine = False

    def observe(self, grid):
            i = int(self.x)
            j = int(self.y)

            true = grid[j][i]

            if true == 1:
                return np.array([1, 0])
            else:
                return np.array([0, 1])

    def is_in_front(self, other):
        dx = other.x - self.x
        dy = other.y - self.y

        dist = math.sqrt(dx**2 + dy**2)

        if dist > self.sensor_range / 10:
            return False

        rad = math.radians(self.angle)

        front_x = math.cos(rad)
        front_y = math.sin(rad)

        dot = dx * front_x + dy * front_y

        return dot > 0
    
    def wall_ahead(self):
        rad = math.radians(self.angle)

        look_x = self.x + math.cos(rad) * self.sensor_range / 10
        look_y = self.y + math.sin(rad) * self.sensor_range / 10

        return not (0 <= look_x < GRID_SIZE and 0 <= look_y < GRID_SIZE)


    def update(self, robots=None, grid=None, dt=1/60):
        self.timer -= dt
        if self.state == "A":
            self.belief_timer -= dt

        if self.timer <= 0:
            if self.state == "A":
                self.state = "B"
                self.timer = int(random.uniform(0, B_MAX_TIME))
                self.angle += 180 + random.uniform(-25, 25)
            else:
                self.belief_timer = BELIEF_TIMER
                self.state = "A"
                self.timer = int(random.expovariate(1 / A_MEAN_TIME))

        if self.state == "A":
            if self.wall_ahead():
                self.state = "B"
                self.timer = int(random.uniform(0, B_MAX_TIME))
                self.angle += 180 + random.uniform(-25, 25)
            else:
                rad = math.radians(self.angle)
                self.x += math.cos(rad) * SPEED * dt / 10
                self.y += math.sin(rad) * SPEED * dt / 10

        if self.state == "A":
            for r in robots:
                if r is self:
                    continue

                if self.is_in_front(r):
                    self.state = "B"
                    self.timer = int(random.uniform(0, B_MAX_TIME))
                    self.angle += 180 + random.uniform(-25, 25)
                    break


        if self.state == "A" and self.belief_timer <= 0:
            ob = self.observe(grid)

            likelihood = self.H @ ob
            self.pro = self.pro * likelihood

            s = np.sum(self.pro)
            if s > 0:
                self.pro = self.pro / s

            self.belief_timer = BELIEF_TIMER

    def get_neighbors(self, robots):

        neighbors = []

        for r in robots:

            if r is self:
                continue

            dx = r.x - self.x
            dy = r.y - self.y

            dist = math.sqrt(dx**2 + dy**2)

            if dist <= self.sensor_range:
                neighbors.append(r)

        return neighbors
    
    def normalize(self, values):
        s = np.sum(values)

        if s > 0:
            return values / s

        return values

    def get_robot_opinion(self):
        idx = int(np.argmax(self.pro))
        return idx, float(self.pro[idx])