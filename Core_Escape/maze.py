import pygame
import math
import random

from config import *
from hud import draw_star


class CircularMaze:

    def __init__(self, difficulty):

        self.difficulty = difficulty

        self.arcs = []
        self.radials = []

        if difficulty == "EASY":

            self.max_angle = math.pi / 2
            self.sectors = 8
            self.vision_radius = 230

        elif difficulty == "NORMAL":

            self.max_angle = (4 * math.pi) / 3
            self.sectors = 16
            self.vision_radius = 185

        else:

            self.max_angle = 2 * math.pi
            self.sectors = 24
            self.vision_radius = 145

        self.generate_solvable_maze()

    def generate_solvable_maze(self):

        self.arcs.clear()
        self.radials.clear()

        visited = [
            [False for _ in range(self.sectors)]
            for _ in range(NUM_RINGS)
        ]

        open_arcs = [
            [False for _ in range(self.sectors)]
            for _ in range(NUM_RINGS + 1)
        ]

        open_radials = [
            [False for _ in range(self.sectors)]
            for _ in range(NUM_RINGS)
        ]

        start_sector = random.randint(
            0, self.sectors - 1
        )

        open_arcs[0][start_sector] = True

        def carve(r, s, prev_dir=None):

            visited[r][s] = True

            directions = [
                (0, 1),
                (0, -1),
                (1, 0),
                (-1, 0)
            ]

            random.shuffle(directions)

            if (
                prev_dir in directions
                and random.random() < 0.8
            ):

                directions.remove(prev_dir)
                directions.append(prev_dir)

            for dr, ds in directions:

                nr = r + dr
                ns = s + ds

                if self.difficulty == "HARD":

                    ns %= self.sectors

                if (
                    0 <= nr < NUM_RINGS
                    and 0 <= ns < self.sectors
                    and not visited[nr][ns]
                ):

                    if dr == 1:

                        open_arcs[r + 1][s] = True

                    elif dr == -1:

                        open_arcs[r][s] = True

                    elif ds == 1:

                        open_radials[r][ns] = True

                    elif ds == -1:

                        open_radials[r][s] = True

                    carve(nr, ns, (dr, ds))

        carve(0, start_sector)

        exit_sector = (
            start_sector
            + self.sectors // 2
            + random.randint(-1, 1)
        ) % self.sectors

        open_arcs[NUM_RINGS][exit_sector] = True

        angle_step = (
            self.max_angle / self.sectors
        )

        self.exit_angle = (
            exit_sector + 0.5
        ) * angle_step

        self.exit_radius = (
            INNER_RADIUS
            + NUM_RINGS * RING_WIDTH
        )

        for r in range(NUM_RINGS + 1):

            rad = INNER_RADIUS + r * RING_WIDTH

            for s in range(self.sectors):

                if not open_arcs[r][s]:

                    self.arcs.append(
                        (
                            rad,
                            s * angle_step,
                            (s + 1) * angle_step
                        )
                    )

        for r in range(NUM_RINGS):

            r1 = INNER_RADIUS + r * RING_WIDTH
            r2 = r1 + RING_WIDTH

            for s in range(self.sectors):

                if (
                    self.difficulty != "HARD"
                    and s == 0
                ):

                    self.radials.append(
                        (0, r1, r2)
                    )

                elif not open_radials[r][s]:

                    self.radials.append(
                        (
                            s * angle_step,
                            r1,
                            r2
                        )
                    )

            if self.difficulty != "HARD":

                self.radials.append(
                    (
                        self.max_angle,
                        r1,
                        r2
                    )
                )

    def get_cell_center(
        self, ring_idx, sector_idx
    ):

        angle_step = (
            self.max_angle / self.sectors
        )

        r = (
            INNER_RADIUS
            + (ring_idx + 0.5) * RING_WIDTH
        )

        a = (
            sector_idx + 0.5
        ) * angle_step

        return (
            CENTER[0] + r * math.cos(a),
            CENTER[1] + r * math.sin(a)
        )

    def draw(self, surface, exit_unlocked):

        pygame.draw.circle(
            surface,
            (255, 241, 225),
            CENTER,
            self.exit_radius
        )

        safe_rect = pygame.Rect(
            CENTER[0] - SAFE_ZONE_SIZE // 2,
            CENTER[1] - SAFE_ZONE_SIZE // 2,
            SAFE_ZONE_SIZE,
            SAFE_ZONE_SIZE
        )

        pygame.draw.rect(
            surface,
            SAFE_ZONE_COLOR,
            safe_rect,
            border_radius=8
        )

        pygame.draw.rect(
            surface,
            SAFE_BORDER,
            safe_rect,
            2,
            border_radius=8
        )

        ex = CENTER[0] + (
            self.exit_radius + 16
        ) * math.cos(self.exit_angle)

        ey = CENTER[1] + (
            self.exit_radius + 16
        ) * math.sin(self.exit_angle)

        if exit_unlocked:

            pygame.draw.circle(
                surface,
                (255, 240, 160),
                (int(ex), int(ey)),
                20
            )

            draw_star(
                surface,
                int(ex),
                int(ey),
                15,
                7,
                EXIT_OPEN_COLOR
            )

        else:

            pygame.draw.circle(
                surface,
                EXIT_LOCKED_COLOR,
                (int(ex), int(ey)),
                13
            )

            pygame.draw.circle(
                surface,
                (255, 255, 255),
                (int(ex), int(ey)),
                13,
                2
            )

        for rad, start_a, end_a in self.arcs:

            rect = pygame.Rect(
                CENTER[0] - rad,
                CENTER[1] - rad,
                rad * 2,
                rad * 2
            )

            pygame.draw.arc(
                surface,
                WALL_COLOR,
                rect,
                -end_a,
                -start_a,
                3
            )

        for angle, r1, r2 in self.radials:

            x1 = CENTER[0] + r1 * math.cos(angle)
            y1 = CENTER[1] + r1 * math.sin(angle)

            x2 = CENTER[0] + r2 * math.cos(angle)
            y2 = CENTER[1] + r2 * math.sin(angle)

            pygame.draw.line(
                surface,
                WALL_COLOR,
                (x1, y1),
                (x2, y2),
                3
            )

    def check_collision(
        self, x, y, radius,
        allow_exit=False
    ):

        dx = x - CENTER[0]
        dy = y - CENTER[1]

        dist = math.hypot(dx, dy)

        angle = math.atan2(dy, dx)

        if angle < 0:

            angle += 2 * math.pi

        if dist + radius > self.exit_radius:

            if allow_exit:

                angle_diff = abs(
                    (
                        angle - self.exit_angle
                        + math.pi
                    ) % (2 * math.pi)
                    - math.pi
                )

                angle_step = (
                    self.max_angle / self.sectors
                )

                if angle_diff > angle_step * 0.45:

                    return True

            else:

                return True

        if self.difficulty != "HARD":

            margin_angle = radius / max(dist, 1)

            if (
                angle < margin_angle * 0.5
                or angle >
                self.max_angle - margin_angle * 0.5
            ):

                if dist > INNER_RADIUS:

                    return True

        for rad, start_a, end_a in self.arcs:

            if abs(dist - rad) < radius:

                if start_a <= angle <= end_a:

                    return True

        for w_angle, r1, r2 in self.radials:

            if r1 - radius <= dist <= r2 + radius:

                lx = CENTER[0] + dist * math.cos(
                    w_angle
                )

                ly = CENTER[1] + dist * math.sin(
                    w_angle
                )

                if math.hypot(x - lx, y - ly) < radius:

                    return True

        return False
