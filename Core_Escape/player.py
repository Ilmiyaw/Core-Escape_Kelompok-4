import pygame
import math

from config import *


class Player:

    def __init__(self):

        self.x = float(CENTER[0])
        self.y = float(CENTER[1])

        self.radius = 4.5
        self.speed = 3.8

        self.lives = 3
        self.max_lives = 3

        self.invulnerable_timer = 0

    def reset_to_safe_zone(self):

        self.x = float(CENTER[0])
        self.y = float(CENTER[1])

        self.invulnerable_timer = 120

    def move(self, maze, exit_unlocked=False):

        if self.invulnerable_timer > 0:

            self.invulnerable_timer -= 1

        mouse_x, mouse_y = pygame.mouse.get_pos()

        dx = mouse_x - self.x
        dy = mouse_y - self.y

        distance = math.hypot(dx, dy)

        if distance > 3:

            angle = math.atan2(dy, dx)

            current_speed = min(
                self.speed,
                distance * 0.25
            )

            vx = math.cos(angle) * current_speed
            vy = math.sin(angle) * current_speed

            if not maze.check_collision(
                self.x + vx,
                self.y,
                self.radius,
                allow_exit=exit_unlocked
            ):

                self.x += vx

            if not maze.check_collision(
                self.x,
                self.y + vy,
                self.radius,
                allow_exit=exit_unlocked
            ):

                self.y += vy

    def in_safe_zone(self):

        half = SAFE_ZONE_SIZE // 2

        return (
            CENTER[0] - half
            <= self.x
            <= CENTER[0] + half
        ) and (
            CENTER[1] - half
            <= self.y
            <= CENTER[1] + half
        )

    def draw(self, surface):

        mouse_pos = pygame.mouse.get_pos()

        pygame.draw.line(
            surface,
            (235, 195, 210),
            (int(self.x), int(self.y)),
            mouse_pos,
            1
        )

        if (
            self.invulnerable_timer > 0
            and
            (self.invulnerable_timer // 6) % 2 == 0
        ):

            return

        px = int(self.x)
        py = int(self.y)

        pygame.draw.ellipse(
            surface,
            PLAYER_COLOR,
            (px - 4, py - 9, 3, 6)
        )

        pygame.draw.ellipse(
            surface,
            PLAYER_COLOR,
            (px + 1, py - 9, 3, 6)
        )

        pygame.draw.circle(
            surface,
            PLAYER_COLOR,
            (px, py),
            int(self.radius)
        )

        pygame.draw.circle(
            surface,
            PLAYER_OUTLINE,
            (px, py),
            int(self.radius),
            1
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
