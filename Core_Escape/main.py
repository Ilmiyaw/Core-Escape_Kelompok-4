import pygame
import math
import sys

from config import *

from menu import (
    draw_menu,
    start_game,
    draw_win,
    draw_gameover
)

from hud import draw_hud
from fog import draw_fog


def main():

    state = "MENU"
    difficulty = "EASY"

    maze = None
    player = None

    monsters = []
    codes = []

    fog_patch = None
    btn_rects = []

    while True:

        clock.tick(FPS)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_ESCAPE
            ):

                if state == "PLAYING":

                    state = "MENU"

                else:

                    pygame.quit()
                    sys.exit()

            if state == "MENU":

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_1:

                        difficulty = "EASY"

                        (
                            maze,
                            player,
                            monsters,
                            codes,
                            fog_patch
                        ) = start_game(difficulty)

                        state = "PLAYING"

                    elif event.key == pygame.K_2:

                        difficulty = "NORMAL"

                        (
                            maze,
                            player,
                            monsters,
                            codes,
                            fog_patch
                        ) = start_game(difficulty)

                        state = "PLAYING"

                    elif event.key == pygame.K_3:

                        difficulty = "HARD"

                        (
                            maze,
                            player,
                            monsters,
                            codes,
                            fog_patch
                        ) = start_game(difficulty)

                        state = "PLAYING"

                elif (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                ):

                    for diff, rect in btn_rects:

                        if rect.collidepoint(event.pos):

                            difficulty = diff

                            (
                                maze,
                                player,
                                monsters,
                                codes,
                                fog_patch
                            ) = start_game(difficulty)

                            state = "PLAYING"

                            break

            elif state in ["WIN", "GAMEOVER"]:

                if (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_r
                ):

                    state = "MENU"

                elif event.type == pygame.MOUSEBUTTONDOWN:

                    state = "MENU"

        if state == "MENU":

            btn_rects = draw_menu()

        elif state == "PLAYING":

            for code in codes:

                if not code.collected:

                    distance = math.hypot(
                        player.x - code.x,
                        player.y - code.y
                    )

                    if distance < (
                        player.radius
                        + code.radius
                        + 4
                    ):

                        code.collected = True

            collected_count = sum(
                1 for c in codes
                if c.collected
            )

            exit_unlocked = (
                collected_count == 4
            )

            player.move(
                maze,
                exit_unlocked
            )

            for m in monsters:

                m.update(player, maze)

                if (
                    player.invulnerable_timer == 0
                    and not player.in_safe_zone()
                ):

                    distance = math.hypot(
                        player.x - m.x,
                        player.y - m.y
                    )

                    if distance < player.radius + m.radius - 1:

                        player.lives -= 1

                        if player.lives <= 0:

                            state = "GAMEOVER"

                            break

                        else:

                            player.reset_to_safe_zone()

            ex = CENTER[0] + (
                maze.exit_radius + 16
            ) * math.cos(maze.exit_angle)

            ey = CENTER[1] + (
                maze.exit_radius + 16
            ) * math.sin(maze.exit_angle)

            exit_distance = math.hypot(
                player.x - ex,
                player.y - ey
            )

            if (
                state == "PLAYING"
                and exit_unlocked
                and exit_distance < player.radius + 20
            ):

                state = "WIN"

            screen.fill(BG_COLOR)

            maze.draw(
                screen,
                exit_unlocked
            )

            for code in codes:

                code.draw(screen)

            player.draw(screen)

            for m in monsters:

                m.draw(screen)

            draw_fog(
                screen,
                player,
                maze,
                fog_patch
            )

            draw_hud(
                screen,
                player,
                difficulty,
                collected_count,
                exit_unlocked
            )

        elif state == "WIN":

            draw_win()

        elif state == "GAMEOVER":

            draw_gameover()

        pygame.display.flip()


if __name__ == "__main__":

    main()
