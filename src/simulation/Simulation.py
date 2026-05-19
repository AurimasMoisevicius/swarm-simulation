import pygame
import numpy as np
from simulation.Arena import generate_grid
from robots.BaseRobot import BaseRobot
from robots.DCRobot import DCRobot
from robots.DMVDRobot import DMVDRobot
from robots.DBBSRobot import DBBSRobot
from robots.WMSRRobot import WMSRRobot
from robots.ByzantineRobot import ByzantineRobot
from Config import GRID_SIZE, CELL_SIZE, H, ALGORITHM, BLACK_RATIO, BYZANTINE_ROBOTS, ROBOTS

class Simulation:
    def __init__(self):
        self.grid = generate_grid()

        if ALGORITHM == "BASE":
            RobotClass = BaseRobot
        elif ALGORITHM == "DC":
            RobotClass = DCRobot
        elif ALGORITHM == "DMVD":
            RobotClass = DMVDRobot
        elif ALGORITHM == "DBBS":
            RobotClass = DBBSRobot
        elif ALGORITHM == "WMSR":
            RobotClass = WMSRRobot
        else:
            raise ValueError(f"Unknown algorithm: {ALGORITHM}")

        self.robots = [RobotClass(H) for _ in range(ROBOTS)]
        self.robots += [ByzantineRobot(H) for _ in range(BYZANTINE_ROBOTS)]

        pygame.init()
        self.screen = pygame.display.set_mode((800, 800))
        self.clock = pygame.time.Clock()

    def run(self):
        running = True

        start_time = pygame.time.get_ticks() / 1000

        while running:
            self.screen.fill((200, 200, 200))

            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False

            for r in self.robots:
                r.update(self.robots, self.grid)

            normal_robots = [
                r for r in self.robots
                if not getattr(r, "is_byzantine", False)
            ]

            decisions = []

            for r in normal_robots:
                idx, _ = r.get_robot_opinion()
                decisions.append(idx)

            all_same = len(set(decisions)) == 1

            beliefs_changed = all(
                len(set(np.round(r.pro, 3))) > 1
                for r in normal_robots
            )

            if all_same and beliefs_changed:
                end_time = pygame.time.get_ticks() / 1000
                total_time = end_time - start_time

                print("\n================================")
                print(f"ALL ROBOTS REACHED CONSENSUS FOR: {ALGORITHM}")
                print(f"Real ratio: {BLACK_RATIO}")
                print(f"Shared hypothesis: {H[decisions[0]][0]}")
                print(f"Convergence time: {total_time:.2f} s")
                print("================================")

                running = False

            for i in range(GRID_SIZE):
                for j in range(GRID_SIZE):
                    color = (0, 0, 0) if self.grid[j][i] == 1 else (255, 255, 255)
                    pygame.draw.rect(
                        self.screen,
                        color,
                        pygame.Rect(
                            i * CELL_SIZE,
                            j * CELL_SIZE,
                            CELL_SIZE,
                            CELL_SIZE
                        )
                    )

            for r in self.robots:
                pygame.draw.circle(
                    self.screen,
                    (255, 0, 0),
                    (int(r.x * CELL_SIZE), int(r.y * CELL_SIZE)),
                    6
                )

            pygame.display.flip()
            self.clock.tick(60)

        for i, r in enumerate(self.robots):
            idx, val = r.get_robot_opinion()

            robot_type = "Byzantine" if getattr(r, "is_byzantine", False) else "Normal"

            print(f"\nRobot {i+1} ({robot_type})")
            print(f"Best black ratio: {H[idx][0]}, confidence: {val:.3f}")
            print(f"Full probabilities: {np.round(r.pro, 3)}")

        pygame.quit()