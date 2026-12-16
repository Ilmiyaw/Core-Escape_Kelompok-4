import pygame
import math

from config import *

def draw_heart(surface, x, y, size, filled=True):

    color = (
        HEART_COLOR
        if filled
        else HEART_EMPTY_COLOR
    )

    r = size // 4

    pygame.draw.circle(
        surface, color,
        (x - r, y - r // 2), r
    )

    pygame.draw.circle(
        surface, color,
        (x + r, y - r // 2), r
    )

    points = [
        (x - size // 2, y - r // 4),
        (x + size // 2, y - r // 4),
        (x, y + size // 2)
    ]

    pygame.draw.polygon(
        surface, color, points
    )

    if filled:

        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (x - r - 2, y - r // 2 - 2),
            3
        )

def draw_star(
    surface, cx, cy,
    outer_r, inner_r, color
):

    points = []

    for i in range(10):

        angle = math.pi / 2 + i * (
            math.pi / 5
        )

        r = outer_r if i % 2 == 0 else inner_r

        px = cx + r * math.cos(angle)
        py = cy - r * math.sin(angle)

        points.append((px, py))

    pygame.draw.polygon(
        surface, color, points
    )

    pygame.draw.polygon(
        surface,
        (255, 255, 255),
        points, 2
    )

def draw_hud(
    surface, player, difficulty,
    collected_count, exit_unlocked
):

    ui_bg_left = pygame.Rect(
        18, 16, 280, 76
    )

    pygame.draw.rect(
        surface,
        BG_COLOR,
        ui_bg_left,
        border_radius=12
    )

    info = font.render(
        f"Mode: {difficulty} | [ESC] Menu",
        True,
        TEXT_DARK
    )

    status = font.render(
        "SAFE ZONE (Aman!)"
        if player.in_safe_zone()
        else "AWAS TERTANGKAP!",
        True,
        (85, 180, 140)
        if player.in_safe_zone()
        else HEART_COLOR
    )

    surface.blit(info, (30, 22))
    surface.blit(status, (30, 54))

    ui_bg_right = pygame.Rect(
        WIDTH - 245, 16, 225, 92
    )

    pygame.draw.rect(
        surface,
        BG_COLOR,
        ui_bg_right,
        border_radius=12
    )

    for i in range(player.max_lives):

        heart_x = WIDTH - 140 + i * 45
        heart_y = 40

        draw_heart(
            surface,
            heart_x,
            heart_y,
            32,
            filled=(i < player.lives)
        )

    code_status_color = (
        (225, 170, 30)
        if exit_unlocked
        else (70, 175, 195)
    )

    code_txt = font.render(
        f"Bintang Kode: {collected_count}/4",
        True,
        code_status_color
    )

    surface.blit(
        code_txt,
        (
            WIDTH - code_txt.get_width() - 30,
            75
        )
    )

    if not exit_unlocked:

        hint_txt = small_font.render(
            "Kumpulkan semua 4 bintang kode di balik kabut!",
            True,
            (235, 225, 245)
        )

    else:

        hint_txt = small_font.render(
            "PORTAL TERBUKA! Cari bintang kuning di tepi luar!",
            True,
            EXIT_OPEN_COLOR
        )

    surface.blit(
        hint_txt,
        (
            CENTER[0] - hint_txt.get_width() // 2,
            HEIGHT - 35
        )
    )
