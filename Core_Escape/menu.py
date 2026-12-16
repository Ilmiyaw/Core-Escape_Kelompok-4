import pygame

from config import *
from maze import CircularMaze
from player import Player
from monster import Monster
from digits import spawn_four_codes
from fog import create_fog_surface

def draw_menu():

    screen.fill(BG_COLOR)

    pygame.draw.circle(
        screen,
        (255, 230, 238),
        (200, 200),
        120
    )

    pygame.draw.circle(
        screen,
        (225, 245, 255),
        (WIDTH - 220, HEIGHT - 200),
        150
    )

    title = title_font.render(
        "CORE ESCAPE",
        True,
        (240, 115, 155)
    )

    sub = font.render(
        "Kumpulkan 4 Bintang dan Keluar dari Labirin!",
        True,
        TEXT_DARK
    )

    esc_info = small_font.render(
        "Tekan [ESC] untuk keluar dari game",
        True,
        (150, 135, 155)
    )

    screen.blit(
        title,
        (
            CENTER[0] - title.get_width() // 2,
            CENTER[1] - 240
        )
    )

    screen.blit(
        sub,
        (
            CENTER[0] - sub.get_width() // 2,
            CENTER[1] - 160
        )
    )

    screen.blit(
        esc_info,
        (
            CENTER[0] - esc_info.get_width() // 2,
            HEIGHT - 50
        )
    )

    buttons = [

        (
            "EASY",
            "[1] EASY - Map 1/4 Lingkaran | Kabut Sedang",
            (115, 195, 130),
            CENTER[1] - 70
        ),

        (
            "NORMAL",
            "[2] NORMAL - Map 2/3 Lingkaran | Kabut Tebal",
            (225, 155, 95),
            CENTER[1] + 15
        ),

        (
            "HARD",
            "[3] HARD - Map Lingkaran Penuh | Kabut Gelap Ekstrem",
            (165, 125, 215),
            CENTER[1] + 100
        )
    ]

    btn_rects = []

    for diff, label, color, y in buttons:

        rect = pygame.Rect(
            CENTER[0] - 340,
            y,
            680,
            62
        )

        pygame.draw.rect(
            screen,
            (255, 255, 255),
            rect,
            border_radius=16
        )

        pygame.draw.rect(
            screen,
            color,
            rect,
            3,
            border_radius=16
        )

        txt = font.render(
            label,
            True,
            color
        )

        screen.blit(
            txt,
            (
                rect.centerx - txt.get_width() // 2,
                rect.centery - txt.get_height() // 2
            )
        )

        btn_rects.append(
            (diff, rect)
        )

    return btn_rects

def start_game(difficulty):

    if difficulty == "EASY":

        m_types = [
            "TANAMAN"
        ]

    elif difficulty == "NORMAL":

        m_types = [
            "TANAMAN",
            "KAKAMORA"
        ]

    else:

        m_types = [
            "TANAMAN",
            "KAKAMORA",
            "LABA-LABA"
        ]

    maze = CircularMaze(difficulty)

    player = Player()

    monsters = [

        Monster(m, maze)

        for m in m_types
    ]

    codes = spawn_four_codes(maze)

    fog_patch = create_fog_surface(
        maze.vision_radius
    )

    return (
        maze,
        player,
        monsters,
        codes,
        fog_patch
    )

def draw_win():

    screen.fill(BG_COLOR)

    t1 = title_font.render(
        "LUAR BIASA, BERHASIL KELUAR!",
        True,
        (240, 175, 45)
    )

    t2 = font.render(
        "Semua 4 Bintang Kode Berhasil Dikumpulkan!",
        True,
        (70, 175, 195)
    )

    t3 = font.render(
        "Klik layar atau tekan [R] untuk kembali ke Menu",
        True,
        TEXT_DARK
    )

    screen.blit(
        t1,
        (
            CENTER[0] - t1.get_width() // 2,
            CENTER[1] - 70
        )
    )

    screen.blit(
        t2,
        (
            CENTER[0] - t2.get_width() // 2,
            CENTER[1]
        )
    )

    screen.blit(
        t3,
        (
            CENTER[0] - t3.get_width() // 2,
            CENTER[1] + 60
        )
    )

def draw_gameover():

    screen.fill(BG_COLOR)

    t1 = title_font.render(
        "YAH, NYAWA HABIS!",
        True,
        HEART_COLOR
    )

    t2 = font.render(
        "Klik layar atau tekan [R] untuk kembali ke menu",
        True,
        TEXT_DARK
    )

    screen.blit(
        t1,
        (
            CENTER[0] - t1.get_width() // 2,
            CENTER[1] - 40
        )
    )

    screen.blit(
        t2,
        (
            CENTER[0] - t2.get_width() // 2,
            CENTER[1] + 30
        )
    )
