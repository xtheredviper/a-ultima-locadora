
import math
import random
from functools import lru_cache

import pygame
import settings as cfg


# BAD ENDING PALETTES

BAD_PALETTES = [
    {
        "floor": (98, 91, 64),
        "wall": (50, 45, 32),
        "shelf": (75, 60, 43),
        "shadow": (38, 34, 25),
        "light": (193, 177, 123)
    },
    {
        "floor": (81, 75, 53),
        "wall": (41, 37, 27),
        "shelf": (65, 53, 39),
        "shadow": (30, 29, 22),
        "light": (155, 142, 96)
    },
    {
        "floor": (64, 68, 56),
        "wall": (32, 40, 32),
        "shelf": (54, 61, 48),
        "shadow": (23, 29, 23),
        "light": (123, 133, 106)
    },
    {
        "floor": (48, 46, 40),
        "wall": (25, 27, 23),
        "shelf": (43, 42, 35),
        "shadow": (16, 20, 16),
        "light": (100, 105, 87)
    }
]


# BAD ENDING MESSAGES

BAD_MESSAGES = [
    "Onde está a saída?",
    "Eu já passei por aqui...",
    "As prateleiras não estavam assim.",
    "Tem alguma coisa me observando.",
    "Não existe uma saída, existe?",
    "Meu primeiro turno de fechamento...",
    "O expediente nunca termina."
]


# SHARED LIGHT EFFECTS

@lru_cache(maxsize=16)
def create_glow(width, height, color, strength):

    glow = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    cx = width / 2
    cy = height / 2

    for y in range(height):
        for x in range(width):

            dx = (x - cx) / cx
            dy = (y - cy) / cy

            distance = math.hypot(dx, dy)

            if distance < 1:

                alpha = int(
                    strength * (1 - distance) ** 2
                )

                glow.set_at(
                    (x, y),
                    (*color, alpha)
                )

    return glow


@lru_cache(maxsize=4)
def create_vignette(width, height, strength):

    overlay = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    cx = width / 2
    cy = height / 2

    for y in range(height):
        for x in range(width):

            dx = (x - cx) / cx
            dy = (y - cy) / cy

            distance = math.hypot(dx, dy)

            alpha = min(
                strength,
                int(distance ** 2 * strength / 2)
            )

            overlay.set_at(
                (x, y),
                (8, 10, 8, alpha)
            )

    return overlay


# BAD ENDING - INFINITE CORRIDOR

def draw_corridor(surface, stage):

    palette = BAD_PALETTES[stage]

    surface.fill(palette["wall"])

    pygame.draw.rect(
        surface,
        palette["floor"],
        (100, 0, 120, cfg.HEIGHT)
    )

    # Repeating floor divisions

    for y in range(0, cfg.HEIGHT, 16):

        pygame.draw.line(
            surface,
            palette["shadow"],
            (104, y),
            (216, y)
        )

    # Side boundaries

    for x in (100, 218):

        pygame.draw.rect(
            surface,
            palette["shadow"],
            (x, 0, 2, cfg.HEIGHT)
        )


# WATCHING EYES

def draw_eye(surface, x, y, player, size=1):

    width = 16 * size
    height = 8 * size

    pygame.draw.ellipse(
        surface,
        (139, 143, 122),
        (
            x - width // 2,
            y - height // 2,
            width,
            height
        )
    )

    direction = pygame.Vector2(
        player.rect.centerx - x,
        player.rect.centery - y
    )

    if direction.length_squared() > 0:
        direction = direction.normalize()

    pupil_x = x + int(
        direction.x * 3 * size
    )

    pupil_y = y + int(
        direction.y * size
    )

    pygame.draw.circle(
        surface,
        (61, 71, 55),
        (pupil_x, pupil_y),
        3 * size
    )

    pygame.draw.circle(
        surface,
        (12, 17, 13),
        (pupil_x, pupil_y),
        2 * size
    )


# DECAYING SHELVES

def draw_corridor_shelf(
    surface, x, y, stage, rng, player
):

    palette = BAD_PALETTES[stage]

    # Small visual deformation

    if stage == 3:
        x += rng.randint(-3, 3)

    rect = pygame.Rect(
        x, y, 36, 80
    )

    pygame.draw.rect(
        surface,
        palette["shadow"],
        rect.move(3, 3)
    )

    pygame.draw.rect(
        surface,
        palette["shelf"],
        rect
    )

    pygame.draw.rect(
        surface,
        palette["shadow"],
        rect,
        2
    )

    # Central divider

    pygame.draw.rect(
        surface,
        palette["light"],
        (x + 17, y + 2, 2, 76)
    )

    cartridge_colors = [
        (95, 85, 65),
        (62, 77, 64),
        (102, 67, 52),
        (111, 100, 77)
    ]

    missing_chance = [
        0.0, 0.15, 0.35, 0.55
    ][stage]

    # Cartridges

    for row in range(9):
        for column in range(2):

            cx = x + 4 + column * 18
            cy = y + 4 + row * 8

            if rng.random() < missing_chance:

                pygame.draw.rect(
                    surface,
                    palette["shadow"],
                    (cx, cy, 10, 6)
                )

                continue

            color = rng.choice(
                cartridge_colors
            )

            pygame.draw.rect(
                surface,
                color,
                (cx, cy, 10, 6)
            )

            # Faded cartridge label

            pygame.draw.rect(
                surface,
                palette["light"],
                (cx + 2, cy + 1, 6, 1)
            )

    # Eyes hidden among cartridges

    if stage >= 2:

        eye_y = y + rng.randint(18, 60)

        draw_eye(
            surface,
            x + 18,
            eye_y,
            player
        )


# CORRIDOR LIGHTING

def draw_corridor_lights(surface, stage):

    palette = BAD_PALETTES[stage]

    strength = [70, 45, 25, 12][stage]

    for y in (35, 120, 205):

        glow = create_glow(
            116,
            100,
            palette["light"],
            strength
        )

        surface.blit(
            glow,
            glow.get_rect(
                center=(160, y)
            )
        )


# PROGRESSIVE DAMAGE

def draw_corridor_damage(
    surface, stage, rng, player, loop_count
):

    if stage == 0:
        return

    # Wall cracks

    for _ in range(stage * 4):

        x = rng.choice([
            rng.randint(8, 52),
            rng.randint(268, 310)
        ])

        y = rng.randint(0, 205)

        pygame.draw.lines(
            surface,
            (15, 18, 14),
            False,
            [
                (x, y),
                (x + 3, y + 9),
                (x - 2, y + 19),
                (x + 5, y + 30)
            ],
            1
        )

    if stage >= 2:

        # Unexplained floor stains

        for _ in range(stage * 4):

            x = rng.randint(108, 205)
            y = rng.randint(0, 230)

            pygame.draw.ellipse(
                surface,
                (34, 36, 28),
                (
                    x,
                    y,
                    rng.randint(3, 10),
                    rng.randint(4, 18)
                )
            )

    if stage == 3:

        # Additional changes after each loop

        if loop_count % 2 == 0:
            eye_y = 24
        else:
            eye_y = 45

        draw_eye(
            surface,
            160,
            eye_y,
            player,
            size=2
        )

        # Red authority lights

        for y in (20, 100, 180):

            pygame.draw.rect(
                surface,
                (105, 43, 43),
                (53, y, 4, 6)
            )

            pygame.draw.rect(
                surface,
                (105, 43, 43),
                (263, y, 4, 6)
            )


# COMPLETE BAD ENDING

def draw_bad_ending(
    surface, player, loop_count
):

    stage = min(loop_count, 3)

    # Stable randomness during each passage

    rng = random.Random(
        1984 + loop_count * 47
    )

    draw_corridor(
        surface,
        stage
    )

    draw_corridor_lights(
        surface,
        stage
    )

    for y in range(0, cfg.HEIGHT, 80):

        draw_corridor_shelf(
            surface,
            64, y,
            stage,
            rng,
            player
        )

        draw_corridor_shelf(
            surface,
            220, y,
            stage,
            rng,
            player
        )

    draw_corridor_damage(
        surface,
        stage,
        rng,
        player,
        loop_count
    )

    # Draw Lia

    player.draw(surface)

    # Increasing darkness

    vignette = create_vignette(
        cfg.WIDTH,
        cfg.HEIGHT,
        [55, 80, 110, 145][stage]
    )

    surface.blit(
        vignette,
        (0, 0)
    )


# GOOD ENDING - DAWN

def draw_dawn_sky(surface):

    top = (57, 49, 78)
    middle = (152, 123, 147)
    bottom = (242, 196, 162)

    # Gradient sky

    for y in range(174):

        progress = y / 173

        if progress < 0.5:

            a = top
            b = middle
            t = progress * 2

        else:

            a = middle
            b = bottom
            t = (progress - 0.5) * 2

        color = tuple(
            int(a[i] + (b[i] - a[i]) * t)
            for i in range(3)
        )

        pygame.draw.line(
            surface,
            color,
            (0, y),
            (cfg.WIDTH - 1, y)
        )

    # Sunrise glow

    glow = create_glow(
        110,
        110,
        (246, 211, 174),
        105
    )

    surface.blit(
        glow,
        glow.get_rect(
            center=(247, 103)
        )
    )

    pygame.draw.circle(
        surface,
        (244, 215, 174),
        (247, 103),
        19
    )

    # Soft clouds

    clouds = [
        (4, 75, 44, 2),
        (22, 80, 52, 2),
        (186, 64, 36, 2),
        (228, 70, 44, 2)
    ]

    for cloud in clouds:

        pygame.draw.rect(
            surface,
            (201, 160, 164),
            cloud
        )


# CITY SKYLINE

def draw_city(surface):

    buildings = [
        (0, 89, 37),
        (39, 70, 27),
        (68, 97, 41),
        (111, 85, 27),
        (140, 99, 29),
        (171, 78, 36),
        (209, 110, 31),
        (270, 83, 50)
    ]

    for index, (x, y, width) in enumerate(buildings):

        color = (
            (100, 91, 112)
            if index % 2
            else (81, 77, 98)
        )

        pygame.draw.rect(
            surface,
            color,
            (x, y, width, 174 - y)
        )

        # Windows

        for wy in range(y + 7, 166, 12):
            for wx in range(x + 3, x + width - 3, 8):

                if (wx + wy + index) % 4 == 0:
                    window_color = (201, 170, 145)
                else:
                    window_color = (66, 62, 82)

                pygame.draw.rect(
                    surface,
                    window_color,
                    (wx, wy, 3, 5)
                )

        # Rooftop antenna

        if index % 3 == 0:

            pygame.draw.line(
                surface,
                (66, 62, 82),
                (x + width // 2, y),
                (x + width // 2, y - 7)
            )


# VIDEO STORE EXTERIOR

def draw_store_exterior(surface):

    # Building structure

    pygame.draw.rect(
        surface,
        (53, 43, 67),
        (9, 108, 116, 66)
    )

    pygame.draw.rect(
        surface,
        (82, 68, 95),
        (5, 105, 124, 5)
    )

    # Main sign

    pygame.draw.rect(
        surface,
        (33, 27, 51),
        (16, 114, 102, 13)
    )

    pygame.draw.rect(
        surface,
        (156, 100, 148),
        (16, 114, 102, 13),
        1
    )

    # Storefront windows

    for x in (19, 83):

        pygame.draw.rect(
            surface,
            (97, 87, 114),
            (x, 132, 32, 35)
        )

        pygame.draw.rect(
            surface,
            (129, 112, 141),
            (x, 132, 32, 35),
            1
        )

        pygame.draw.line(
            surface,
            (53, 43, 67),
            (x + 16, 132),
            (x + 16, 167),
            2
        )

        # Glass reflections

        pygame.draw.line(
            surface,
            (154, 143, 168),
            (x + 4, 135),
            (x + 4, 148)
        )

        # Interior shelves

        for y in (149, 158):

            pygame.draw.line(
                surface,
                (65, 53, 78),
                (x + 2, y),
                (x + 30, y),
                2
            )

    # Entrance

    pygame.draw.rect(
        surface,
        (34, 37, 56),
        (60, 132, 17, 42)
    )

    pygame.draw.rect(
        surface,
        (129, 112, 141),
        (60, 132, 17, 42),
        1
    )

    pygame.draw.rect(
        surface,
        (101, 93, 119),
        (64, 136, 9, 25)
    )

    pygame.draw.rect(
        surface,
        (196, 185, 187),
        (73, 157, 2, 5)
    )


# STREET AND SIDEWALK

def draw_street(surface):

    # Sidewalk

    pygame.draw.rect(
        surface,
        (135, 123, 129),
        (0, 174, cfg.WIDTH, 22)
    )

    for x in range(0, cfg.WIDTH, 32):

        pygame.draw.line(
            surface,
            (113, 101, 112),
            (x, 174),
            (x, 195)
        )

    pygame.draw.line(
        surface,
        (185, 163, 158),
        (0, 175),
        (cfg.WIDTH - 1, 175)
    )

    # Curb

    pygame.draw.rect(
        surface,
        (185, 163, 158),
        (0, 194, cfg.WIDTH, 3)
    )

    # Asphalt

    pygame.draw.rect(
        surface,
        (73, 71, 85),
        (0, 197, cfg.WIDTH, 43)
    )

    # Road markings

    for x in range(0, cfg.WIDTH, 36):

        pygame.draw.rect(
            surface,
            (166, 153, 148),
            (x, 219, 19, 2)
        )


# DISTANT BIRDS

def draw_birds(surface):

    ticks = pygame.time.get_ticks()

    for i in range(3):

        x = int(
            150 + i * 17 + (ticks / 400) % 50
        )

        y = 70 + i * 5

        wing = int(
            2 + math.sin(ticks / 350 + i)
        )

        pygame.draw.lines(
            surface,
            (75, 65, 85),
            False,
            [
                (x - 3, y - wing),
                (x, y),
                (x + 3, y - wing)
            ]
        )


# COMPLETE GOOD ENDING

def draw_good_ending(surface, player):

    draw_dawn_sky(surface)

    draw_city(surface)

    draw_birds(surface)

    draw_store_exterior(surface)

    draw_street(surface)

    # Lia's shadow

    pygame.draw.ellipse(
        surface,
        (81, 70, 88),
        (169, 185, 23, 5)
    )

    # Draw Lia at her normal visual size

    original_position = player.rect.topleft

    try:

        player.rect.midbottom = (
            181, 189
        )

        player.draw(surface)

    finally:

        player.rect.topleft = (
            original_position
        )


# HIGH-RESOLUTION TEXT

def draw_centered(
    surface, message, font, color, y
):

    text = font.render(
        message,
        True,
        color
    )

    surface.blit(
        text,
        text.get_rect(
            center=(
                surface.get_width() // 2,
                y
            )
        )
    )


# CACHED FONTS

@lru_cache(maxsize=4)
def get_exterior_font(size):

    return pygame.font.SysFont(
        "consolas",
        size,
        bold=True
    )


# RETURN TO MENU HINT

def draw_ending_menu_hint(surface):

    width, height = surface.get_size()

    hint_font = get_exterior_font(
        5 * cfg.SCALE
    )

    hint = hint_font.render(
        "[ESC] Voltar ao menu",
        True,
        (160, 165, 150)
    )

    surface.blit(
        hint,
        (
            width - hint.get_width() - 16,
            height - hint.get_height() - 8
        )
    )


# BAD ENDING INTERFACE

def draw_bad_ending_ui(
    surface, font, title_font, loop_count
):

    width, height = surface.get_size()

    # Dark text background

    panel_height = 75

    overlay = pygame.Surface(
        (width, panel_height),
        pygame.SRCALPHA
    )

    overlay.fill(
        (8, 10, 8, 180)
    )

    surface.blit(
        overlay,
        (0, height - panel_height)
    )

    # Progressive messages

    if loop_count < len(BAD_MESSAGES):

        message = BAD_MESSAGES[loop_count]

    else:

        message = "SEM DEVOLUÇÃO"

    draw_centered(
        surface,
        message,
        font,
        (214, 209, 187),
        height - 48
    )

    # Return to main menu

    draw_ending_menu_hint(surface)


# GOOD ENDING INTERFACE

def draw_good_ending_ui(
    surface, font, title_font, ending_font
):

    width, height = surface.get_size()

    sx = width / cfg.WIDTH
    sy = height / cfg.HEIGHT

    # Storefront sign

    sign_font = get_exterior_font(
        max(1, int(6 * sx))
    )

    sign = sign_font.render(
        "A ÚLTIMA LOCADORA",
        True,
        (213, 164, 203)
    )

    surface.blit(
        sign,
        sign.get_rect(
            center=(
                int(67 * sx),
                int(120.5 * sy)
            )
        )
    )

    # Ending title

    draw_centered(
        surface,
        "A ÚLTIMA LOCADORA",
        ending_font,
        (241, 233, 255),
        int(24 * sy)
    )

    draw_centered(
        surface,
        "DEVOLUÇÃO CONCLUÍDA",
        title_font,
        (241, 211, 174),
        int(40 * sy)
    )

    # Closing text background

    panel_height = int(29 * sy)

    overlay = pygame.Surface(
        (width, panel_height),
        pygame.SRCALPHA
    )

    overlay.fill(
        (33, 27, 51, 200)
    )

    surface.blit(
        overlay,
        (0, height - panel_height)
    )

    draw_centered(
        surface,
        "Alguns jogos não deveriam ser jogados.",
        font,
        (241, 233, 255),
        int(222 * sy)
    )

    draw_centered(
        surface,
        "FIM",
        font,
        (241, 211, 174),
        int(234 * sy)
    )
