import pygame

from config import *

def create_fog_surface(vision_radius):

    fog = pygame.Surface(
        (
            vision_radius * 2,
            vision_radius * 2
        ),
        pygame.SRCALPHA
    )

    fog.fill((45, 38, 58, 238))

    for r in range(
        vision_radius, 0, -3
    ):

        alpha = int(
            238 * (r / vision_radius) ** 2.2
        )

        pygame.draw.circle(
            fog,
            (45, 38, 58, alpha),
            (
                vision_radius,
                vision_radius
            ),
            r
        )

    return fog

fog_layer = pygame.Surface(
    (WIDTH, HEIGHT),
    pygame.SRCALPHA
)

def draw_fog(
    surface, player, maze, fog_patch
):

    fog_layer.fill(
        (45, 38, 58, 238)
    )

    vr = maze.vision_radius

    fog_layer.blit(
        fog_patch,
        (
            int(player.x) - vr,
            int(player.y) - vr
        ),
        special_flags=pygame.BLEND_RGBA_MIN
    )

    surface.blit(
        fog_layer,
        (0, 0)
    )
