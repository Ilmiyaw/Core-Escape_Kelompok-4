import pygame
import math
import random

from config import *


class Monster:

    def __init__(self, m_type, maze):

        self.type = m_type

        if m_type == "TANAMAN":

            self.color = PLANT_COLOR
            self.speed = 1.3
            self.radius = 7

        elif m_type == "KAKAMORA":

            self.color = KAKAMORA_COLOR
            self.speed = 2.9
            self.radius = 5.5

        else:

            self.color = SPIDER_COLOR
            self.speed = 2.2
            self.radius = 6.5

        ring_idx = random.randint(
            5, NUM_RINGS - 1
        )

        sector_idx = random.randint(
            0, maze.sectors - 1
        )

        self.x, self.y = maze.get_cell_center(
            ring_idx,
            sector_idx
        )

        self.dir_angle = random.uniform(
            0, 2 * math.pi
        )

        self.stuck_timer = 0

    def update(self, player, maze):

        if player.in_safe_zone():

            dx = math.cos(
                self.dir_angle
            ) * self.speed

            dy = math.sin(
                self.dir_angle
            ) * self.speed

            nx = self.x + dx
            ny = self.y + dy

            if (
                maze.check_collision(
                    nx, ny,
                    self.radius,
                    allow_exit=False
                )
                or math.hypot(
                    nx - CENTER[0],
                    ny - CENTER[1]
                ) < INNER_RADIUS + 10
            ):

                self.dir_angle = random.uniform(
                    0, 2 * math.pi
                )

            else:

                self.x = nx
                self.y = ny

            return

        angle = math.atan2(
            player.y - self.y,
            player.x - self.x
        )

        dx = math.cos(angle) * self.speed
        dy = math.sin(angle) * self.speed

        moved = False

        if math.hypot(
            self.x + dx - CENTER[0],
            self.y + dy - CENTER[1]
        ) > INNER_RADIUS + 8:

            if not maze.check_collision(
                self.x + dx,
                self.y,
                self.radius,
                allow_exit=False
            ):

                self.x += dx
                moved = True

            if not maze.check_collision(
                self.x,
                self.y + dy,
                self.radius,
                allow_exit=False
            ):

                self.y += dy
                moved = True

        if not moved:

            self.stuck_timer += 1

            slide_angle = angle + (
                math.pi / 2
                if (self.stuck_timer // 25) % 2 == 0
                else -math.pi / 2
            )

            sdx = math.cos(
                slide_angle
            ) * self.speed

            sdy = math.sin(
                slide_angle
            ) * self.speed

            if math.hypot(
                self.x + sdx - CENTER[0],
                self.y + sdy - CENTER[1]
            ) > INNER_RADIUS + 8:

                if not maze.check_collision(
                    self.x + sdx,
                    self.y,
                    self.radius,
                    allow_exit=False
                ):

                    self.x += sdx

                if not maze.check_collision(
                    self.x,
                    self.y + sdy,
                    self.radius,
                    allow_exit=False
                ):

                    self.y += sdy

        else:

            self.stuck_timer = 0

    def draw(self, surface):

        px = int(self.x)
        py = int(self.y)

        if self.type == "TANAMAN":

            for i in range(6):

                ang = i * (math.pi / 3)

                bx = px + int(
                    math.cos(ang) * 5
                )

                by = py + int(
                    math.sin(ang) * 5
                )

                pygame.draw.circle(
                    surface,
                    PLANT_PETAL,
                    (bx, by),
                    3
                )

            pygame.draw.circle(
                surface,
                (255, 225, 110),
                (px, py),
                5
            )

            pygame.draw.circle(
                surface,
                TEXT_DARK,
                (px - 2, py - 1),
                1
            )

            pygame.draw.circle(
                surface,
                TEXT_DARK,
                (px + 2, py - 1),
                1
            )

        elif self.type == "KAKAMORA":

            pygame.draw.ellipse(
                surface,
                (110, 200, 120),
                (px - 5, py - 9, 5, 3)
            )

            pygame.draw.ellipse(
                surface,
                (110, 200, 120),
                (px, py - 9, 5, 3)
            )

            pygame.draw.circle(
                surface,
                self.color,
                (px, py),
                int(self.radius)
            )

            pygame.draw.circle(
                surface,
                (255, 255, 255),
                (px - 2, py - 1),
                2
            )

            pygame.draw.circle(
                surface,
                (255, 255, 255),
                (px + 2, py - 1),
                2
            )

            pygame.draw.circle(
                surface,
                TEXT_DARK,
                (px - 2, py - 1),
                1
            )

            pygame.draw.circle(
                surface,
                TEXT_DARK,
                (px + 2, py - 1),
                1
            )

        else:

            for i in range(4):

                ang = (
                    math.pi / 4
                ) * i + 0.3

                lx = math.cos(ang) * (
                    self.radius + 3
                )

                ly = math.sin(ang) * (
                    self.radius + 3
                )

                pygame.draw.line(
                    surface,
                    (150, 115, 195),
                    (px - lx, py - ly),
                    (px + lx, py + ly),
                    2
                )

            pygame.draw.circle(
                surface,
                self.color,
                (px, py),
                int(self.radius) - 1
            )

            pygame.draw.circle(
                surface,
                (255, 255, 255),
                (px - 2, py - 1),
                2
            )

            pygame.draw.circle(
                surface,
                (255, 255, 255),
                (px + 2, py - 1),
                2
            )

            pygame.draw.circle(
                surface,
                TEXT_DARK,
                (px - 2, py - 1),
                1
            )

            pygame.draw.circle(
                surface,
                TEXT_DARK,
                (px + 2, py - 1),
                1
            )
