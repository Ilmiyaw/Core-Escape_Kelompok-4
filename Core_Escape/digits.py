import random

from config import *
from hud import draw_star


class CodeFragment:

    def __init__(self, part_num, x, y):

        self.part_num = part_num

        self.x = x
        self.y = y

        self.radius = 9
        self.collected = False

    def draw(self, surface):

        if self.collected:

            return

        draw_star(
            surface,
            int(self.x),
            int(self.y),
            11,
            5,
            CODE_COLOR
        )

        txt = small_font.render(
            str(self.part_num),
            True,
            TEXT_DARK
        )

        surface.blit(
            txt,
            (
                self.x - txt.get_width() // 2,
                self.y - txt.get_height() // 2
            )
        )

def spawn_four_codes(maze):

    outer_cells = [

        (r, s)

        for r in range(5, NUM_RINGS)

        for s in range(maze.sectors)
    ]

    random.shuffle(outer_cells)

    chosen_cells = outer_cells[:4]

    codes = []

    for idx, (r, s) in enumerate(
        chosen_cells,
        start=1
    ):

        cx, cy = maze.get_cell_center(r, s)

        codes.append(
            CodeFragment(idx, cx, cy)
        )

    return codes
