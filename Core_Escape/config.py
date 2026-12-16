import pygame

pygame.init()

display_info = pygame.display.Info()

WIDTH = display_info.current_w
HEIGHT = display_info.current_h

CENTER = (WIDTH // 2, HEIGHT // 2)
FPS = 60

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT),
    pygame.FULLSCREEN
)

pygame.display.set_caption(
    "Core Escape - Nightmare Cute Edition"
)

clock = pygame.time.Clock()

BG_COLOR = (255, 248, 240)
TEXT_DARK = (90, 75, 95)
WALL_COLOR = (130, 185, 235)

SAFE_ZONE_COLOR = (168, 230, 207)
SAFE_BORDER = (110, 200, 165)

PLAYER_COLOR = (255, 175, 200)
PLAYER_OUTLINE = (220, 120, 155)
BLUSH_COLOR = (255, 110, 140)

EXIT_LOCKED_COLOR = (200, 195, 205)
EXIT_OPEN_COLOR = (255, 215, 90)
CODE_COLOR = (130, 235, 245)

HEART_COLOR = (255, 105, 135)
HEART_EMPTY_COLOR = (230, 215, 220)

PLANT_COLOR = (135, 215, 145)
PLANT_PETAL = (255, 155, 185)
KAKAMORA_COLOR = (210, 160, 115)
SPIDER_COLOR = (195, 160, 235)

font_name = (
    "Comic Sans MS"
    if "comicsansms" in pygame.font.get_fonts()
    else "Arial"
)

font = pygame.font.SysFont(
    font_name, 22, bold=True
)

small_font = pygame.font.SysFont(
    font_name, 15, bold=True
)

title_font = pygame.font.SysFont(
    font_name, 54, bold=True
)

NUM_RINGS = 11

MAX_MAZE_RADIUS = int(
    min(WIDTH, HEIGHT) * 0.44
)

INNER_RADIUS = int(
    MAX_MAZE_RADIUS * 0.18
)

RING_WIDTH = int(
    (MAX_MAZE_RADIUS - INNER_RADIUS)
    / NUM_RINGS
)

SAFE_ZONE_SIZE = int(
    INNER_RADIUS * 1.15
)
