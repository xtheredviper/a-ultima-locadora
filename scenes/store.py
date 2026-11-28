import math
import pygame
import settings as cfg

from functools import lru_cache


# ========================================
# STORE GEOMETRY
# ========================================

SHELF_POSITIONS = [
    (40, 40),
    (96, 40),
    (152, 40),
    (40, 144),
    (96, 144),
    (152, 144)
]

BOX_POSITIONS = [
    (220, 150),
    (220, 172),
    (280, 150)
]


# ========================================
# FLOOR
# ========================================

def draw_floor(surface):

    for y in range(0, cfg.HEIGHT, cfg.TILE_SIZE):

        for x in range(0, cfg.WIDTH, cfg.TILE_SIZE):

            column = x // cfg.TILE_SIZE
            row = y // cfg.TILE_SIZE

            if (column + row) % 2 == 0:
                color = cfg.FLOOR_LIGHT
            else:
                color = cfg.FLOOR_DARK

            pygame.draw.rect(
                surface,
                color,
                (x, y, cfg.TILE_SIZE, cfg.TILE_SIZE)
            )


# ========================================
# WALLS
# ========================================

def draw_walls(surface):

    pygame.draw.rect(
        surface,
        cfg.WALL_COLOR,
        surface.get_rect(),
        cfg.WALL_SIZE
    )

    pygame.draw.rect(
        surface,
        cfg.WALL_SHADOW,
        surface.get_rect(),
        4
    )

    pygame.draw.line(
        surface,
        cfg.WALL_HIGHLIGHT,
        (16, 16),
        (304, 16),
        2
    )


# ========================================
# NEON LIGHTING
# ========================================

@lru_cache(maxsize=12)
def create_glow(width, height, color, strength):

    glow = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    center_x = width / 2
    center_y = height / 2

    for y in range(height):

        for x in range(width):

            dx = (x - center_x) / center_x
            dy = (y - center_y) / center_y

            distance = math.hypot(dx, dy)

            if distance < 1:

                opacity = int(
                    strength * (1 - distance) ** 2
                )

                glow.set_at(
                    (x, y),
                    (*color, opacity)
                )

    return glow


def draw_glow(
    surface, x, y,
    width, height,
    color, strength
):

    glow = create_glow(
        width, height, color, strength
    )

    surface.blit(
        glow,
        glow.get_rect(center=(x, y))
    )


def draw_ambient_lighting(surface, stage):

    if stage == 2:
        return

    strength = 85

    if stage == 1:
        strength = 35

    # Magenta near the entrance sign

    draw_glow(
        surface,
        100, 20,
        190, 130,
        cfg.NEON_MAGENTA,
        strength
    )

    # Purple near the shelves

    draw_glow(
        surface,
        75, 100,
        150, 170,
        cfg.NEON_PURPLE,
        strength // 2
    )

    # Cyan near the counter

    draw_glow(
        surface,
        263, 60,
        130, 145,
        cfg.NEON_CYAN,
        strength
    )

    # Light near the door

    draw_glow(
        surface,
        136, 215,
        85, 65,
        cfg.NEON_CYAN,
        strength // 2
    )


# ========================================
# SHELVES
# ========================================

def draw_shelf(
    surface, x, y,
    width=32, height=80,
    decayed=False
):

    if decayed:

        wood = (75, 60, 43)
        shadow = (43, 37, 26)
        highlight = (102, 84, 57)

        cartridge_colors = [
            (95, 85, 65),
            (62, 77, 64),
            (102, 67, 52),
            (111, 100, 77),
            (77, 88, 65)
        ]

    else:

        wood = cfg.SHELF_WOOD
        shadow = cfg.SHELF_SHADOW
        highlight = cfg.SHELF_HIGHLIGHT

        cartridge_colors = cfg.CARTRIDGE_COLORS

    # Shadow

    pygame.draw.rect(
        surface,
        shadow,
        (x + 3, y + 3, width, height)
    )

    # Wooden structure

    pygame.draw.rect(
        surface,
        wood,
        (x, y, width, height)
    )

    pygame.draw.rect(
        surface,
        shadow,
        (x, y, width, height),
        2
    )

    # Central divider

    pygame.draw.rect(
        surface,
        highlight,
        (
            x + width // 2 - 1,
            y + 2,
            2,
            height - 4
        )
    )

    # Cartridges

    rows = (height - 8) // 8

    for row in range(rows):

        for column in range(2):

            cartridge_x = (
                x + 4 + column * (width // 2)
            )

            cartridge_y = y + 4 + row * 8

            color = cartridge_colors[
                (row + column)
                % len(cartridge_colors)
            ]

            pygame.draw.rect(
                surface,
                color,
                (
                    cartridge_x,
                    cartridge_y,
                    width // 2 - 8,
                    6
                )
            )


def draw_shelves(surface, stage):

    for x, y in SHELF_POSITIONS:

        draw_shelf(
            surface,
            x, y,
            height=64
        )

        if stage == 2:
            continue

        if y == 40:
            color = cfg.NEON_PURPLE
        else:
            color = cfg.NEON_CYAN

        if stage == 1:

            color = tuple(
                int(value * 0.55)
                for value in color
            )

        # Illuminated shelf trim

        pygame.draw.line(
            surface,
            color,
            (x + 2, y + 1),
            (x + 29, y + 1)
        )


# ========================================
# COUNTER
# ========================================

def draw_counter(surface, stage):

    pygame.draw.rect(
        surface,
        cfg.DEVICE_SHADOW,
        (219, 43, 76, 40)
    )

    pygame.draw.rect(
        surface,
        cfg.COUNTER_WOOD,
        (216, 40, 76, 40)
    )

    pygame.draw.rect(
        surface,
        cfg.COUNTER_TOP,
        (218, 42, 72, 30)
    )

    # Neon counter trim

    if stage != 2:

        color = cfg.NEON_MAGENTA

        if stage == 1:
            color = (125, 46, 89)

        pygame.draw.line(
            surface,
            color,
            (217, 76),
            (291, 76),
            2
        )


# ========================================
# CRT TELEVISION
# ========================================

def draw_tv(surface, x, y):

    pygame.draw.rect(
        surface,
        cfg.DEVICE_SHADOW,
        (x + 3, y + 3, 34, 28),
        border_radius=3
    )

    pygame.draw.rect(
        surface,
        cfg.DEVICE_BODY,
        (x, y, 34, 28),
        border_radius=3
    )

    # Screen

    pygame.draw.rect(
        surface,
        cfg.TV_SCREEN_OFF,
        (x + 3, y + 3, 23, 20),
        border_radius=3
    )

    # Screen reflection

    pygame.draw.line(
        surface,
        cfg.TV_SCREEN_REFLECTION,
        (x + 6, y + 6),
        (x + 12, y + 6)
    )

    # Control buttons

    for i in range(3):

        pygame.draw.rect(
            surface,
            cfg.DEVICE_SHADOW,
            (x + 29, y + 5 + i * 5, 3, 3)
        )

    # Standby indicator

    pygame.draw.rect(
        surface,
        cfg.LED_RED,
        (x + 29, y + 22, 3, 3)
    )


# ========================================
# GAME CONSOLE
# ========================================

def draw_console(surface, x, y):

    pygame.draw.rect(
        surface,
        cfg.DEVICE_SHADOW,
        (x + 2, y + 2, 24, 12)
    )

    pygame.draw.rect(
        surface,
        cfg.CONSOLE_COLOR,
        (x, y, 24, 12),
        border_radius=1
    )

    # Cartridge slot

    pygame.draw.rect(
        surface,
        cfg.DEVICE_BODY,
        (x + 4, y + 2, 15, 3)
    )

    # Control buttons

    pygame.draw.rect(
        surface,
        cfg.DEVICE_BODY,
        (x + 4, y + 7, 5, 3)
    )

    pygame.draw.rect(
        surface,
        cfg.DEVICE_BODY,
        (x + 11, y + 7, 5, 3)
    )

    # Power indicator

    pygame.draw.rect(
        surface,
        cfg.NEON_CYAN,
        (x + 20, y + 7, 2, 2)
    )


# ========================================
# STORAGE BOXES
# ========================================

def draw_box(surface, x, y, size=18):

    pygame.draw.rect(
        surface,
        cfg.DEVICE_SHADOW,
        (x + 2, y + 2, size, size)
    )

    pygame.draw.rect(
        surface,
        cfg.BOX_COLOR,
        (x, y, size, size)
    )

    pygame.draw.rect(
        surface,
        cfg.BOX_SHADOW,
        (x, y, size, size),
        1
    )

    pygame.draw.rect(
        surface,
        cfg.BOX_TAPE,
        (
            x + size // 2 - 1,
            y,
            3,
            size
        )
    )


# ========================================
# MYSTERIOUS CARTRIDGES
# ========================================

def draw_mysterious_box(surface, x, y):

    pygame.draw.rect(
        surface,
        cfg.DEVICE_SHADOW,
        (x + 2, y + 2, 28, 22)
    )

    pygame.draw.rect(
        surface,
        cfg.BOX_SHADOW,
        (x, y, 28, 22)
    )

    pygame.draw.rect(
        surface,
        cfg.BOX_TAPE,
        (x + 2, y + 2, 24, 18)
    )

    for i in range(3):

        cartridge_x = x + 3 + i * 8

        pygame.draw.rect(
            surface,
            cfg.MYSTERIOUS_CARTRIDGE,
            (cartridge_x, y + 4, 6, 14)
        )

        pygame.draw.rect(
            surface,
            cfg.CARTRIDGE_LABEL,
            (cartridge_x + 1, y + 6, 4, 6)
        )


# ========================================
# STORAGE ROOM
# ========================================

def draw_storage(surface):

    pygame.draw.rect(
        surface,
        cfg.STORAGE_FLOOR,
        (208, 136, 96, 88)
    )

    walls = [
        (208, 136, 6, 88),
        (208, 136, 32, 6),
        (272, 136, 32, 6)
    ]

    for wall in walls:

        pygame.draw.rect(
            surface,
            cfg.WALL_SHADOW,
            wall
        )

    for x, y in BOX_POSITIONS:

        draw_box(surface, x, y)

    draw_mysterious_box(
        surface,
        268, 194
    )


# ========================================
# EXIT DOOR - WITHOUT SIGN
# ========================================

def draw_exit(surface, stage):

    # Door frame

    pygame.draw.rect(
        surface,
        cfg.DOOR_FRAME,
        (120, 224, 32, 16)
    )

    # Left glass panel

    pygame.draw.rect(
        surface,
        cfg.DOOR_GLASS,
        (122, 226, 12, 14)
    )

    # Right glass panel

    pygame.draw.rect(
        surface,
        cfg.DOOR_GLASS,
        (138, 226, 12, 14)
    )

    # Handles

    for x in (130, 140):

        pygame.draw.rect(
            surface,
            cfg.DOOR_HANDLE,
            (x, 231, 2, 5)
        )

    # Exit sign intentionally removed.


# ========================================
# NEON STORE SIGN
# ========================================

def draw_neon_sign(surface, stage):

    if stage == 2:
        return

    color = cfg.NEON_MAGENTA

    if stage == 1:
        color = (130, 57, 100)

    # Wall light strips

    pygame.draw.line(
        surface,
        cfg.NEON_PURPLE if stage != 1
        else (90, 50, 130),
        (16, 16),
        (304, 16)
    )

    side_color = cfg.NEON_CYAN

    if stage == 1:
        side_color = (55, 95, 100)

    pygame.draw.line(
        surface,
        side_color,
        (16, 20),
        (16, 218)
    )

    pygame.draw.line(
        surface,
        side_color,
        (303, 20),
        (303, 218)
    )

    # Main sign frame

    pygame.draw.rect(
        surface,
        cfg.MIDNIGHT,
        (94, 3, 132, 11),
        border_radius=2
    )

    pygame.draw.rect(
        surface,
        color,
        (94, 3, 132, 11),
        1,
        border_radius=2
    )


# ========================================
# REALITY DETERIORATION
# ========================================

def apply_deterioration(surface, stage):

    # STAGE 1 - ANOMALY

    if stage == 1:

        surface.fill(
            (205, 190, 210),
            special_flags=pygame.BLEND_RGB_MULT
        )

    # STAGE 2 - COLLAPSE

    elif stage == 2:

        # Remove original neon colors

        if hasattr(pygame.transform, "grayscale"):

            gray = pygame.transform.grayscale(
                surface
            )

            surface.blit(gray, (0, 0))

        # Cold institutional tint

        surface.fill(
            (145, 166, 151),
            special_flags=pygame.BLEND_RGB_MULT
        )

        # Six identical doors

        door_positions = [

            # Upper wall

            (40, 0),
            (96, 0),
            (152, 0),
            (244, 0),

            # Lower wall

            (40, 224),
            (120, 224)
        ]

        for x, y in door_positions:

            # Door frame

            pygame.draw.rect(
                surface,
                (17, 22, 20),
                (x, y, 32, 16)
            )

            pygame.draw.rect(
                surface,
                (129, 136, 123),
                (x, y, 32, 16),
                1
            )

            # Left glass panel

            pygame.draw.rect(
                surface,
                (83, 103, 96),
                (x + 2, y + 2, 12, 14)
            )

            # Right glass panel

            pygame.draw.rect(
                surface,
                (83, 103, 96),
                (x + 18, y + 2, 12, 14)
            )

            # Glass reflections

            for offset in (3, 19):

                pygame.draw.line(
                    surface,
                    (129, 136, 123),
                    (x + offset, y + 3),
                    (x + offset + 9, y + 3)
                )

            # Central divider

            pygame.draw.rect(
                surface,
                (17, 22, 20),
                (x + 15, y, 2, 16)
            )

            # Door handles

            for offset in (10, 20):

                pygame.draw.rect(
                    surface,
                    (173, 179, 166),
                    (x + offset, y + 7, 2, 5)
                )


# ========================================
# TELEVISION INTERFERENCE
# ========================================

def draw_interference(surface):

    screen = pygame.Rect(
        225, 46, 23, 20
    )

    pygame.draw.rect(
        surface,
        (65, 84, 81),
        screen,
        border_radius=3
    )

    ticks = pygame.time.get_ticks() // 180

    colors = [
        (110, 139, 133),
        (162, 181, 168),
        (76, 94, 86)
    ]

    for i in range(42):

        x = screen.x + 2 + (
            i * 7 + ticks
        ) % 17

        y = screen.y + 2 + (
            i * 3 + ticks
        ) % 15

        pygame.draw.rect(
            surface,
            colors[i % len(colors)],
            (x, y, 2, 1)
        )


# ========================================
# THE OBSERVER
# ========================================

def draw_observer_eye(surface, player):

    pygame.draw.rect(
        surface,
        (29, 38, 32),
        (225, 46, 23, 20),
        border_radius=3
    )

    # Sclera

    pygame.draw.ellipse(
        surface,
        (172, 175, 151),
        (228, 51, 17, 9)
    )

    eye_x = 236
    eye_y = 55

    if player is not None:

        direction = pygame.Vector2(
            player.rect.centerx - 236,
            player.rect.centery - 55
        )

        if direction.length() > 0:

            direction = direction.normalize()

        eye_x += int(direction.x * 3)
        eye_y += int(direction.y * 2)

    # Iris

    pygame.draw.circle(
        surface,
        (73, 83, 66),
        (eye_x, eye_y),
        3
    )

    # Pupil

    pygame.draw.circle(
        surface,
        (23, 29, 23),
        (eye_x, eye_y),
        2
    )


# ========================================
# COLLISIONS
# ========================================

def get_obstacles():

    obstacles = []

    # Shelves

    for x, y in SHELF_POSITIONS:

        obstacles.append(
            pygame.Rect(
                x, y, 32, 64
            )
        )

    # Counter

    obstacles.append(
        pygame.Rect(
            216, 40, 76, 40
        )
    )

    # Storage walls

    obstacles.extend([
        pygame.Rect(208, 136, 6, 88),
        pygame.Rect(208, 136, 32, 6),
        pygame.Rect(272, 136, 32, 6)
    ])

    # Storage boxes

    for x, y in BOX_POSITIONS:

        obstacles.append(
            pygame.Rect(
                x, y, 18, 18
            )
        )

    # Mysterious cartridge box

    obstacles.append(
        pygame.Rect(
            268, 194, 28, 22
        )
    )

    return obstacles


# ========================================
# COMPLETE STORE RENDERING
# ========================================

def draw_store(surface, stage=0, player=None):

    surface.fill(cfg.BACKGROUND)

    draw_floor(surface)

    draw_walls(surface)

    draw_storage(surface)

    draw_ambient_lighting(
        surface, stage
    )

    draw_shelves(
        surface, stage
    )

    draw_counter(
        surface, stage
    )

    draw_tv(
        surface,
        222, 43
    )

    draw_console(
        surface,
        262, 55
    )

    draw_exit(
        surface, stage
    )

    draw_neon_sign(
        surface, stage
    )

    apply_deterioration(
        surface, stage
    )

    # Stage-specific anomalies

    if stage == 1:

        draw_interference(surface)

    elif stage == 2:

        draw_observer_eye(
            surface,
            player
        )


# ========================================
# HIGH-RESOLUTION STORE TEXT
# ========================================

@lru_cache(maxsize=8)
def get_sign_font(size):

    return pygame.font.SysFont(
        "consolas",
        size,
        bold=True
    )


def draw_store_ui(surface, stage=0):

    width, height = surface.get_size()

    scale_x = width / cfg.WIDTH
    scale_y = height / cfg.HEIGHT

    # Main neon sign

    if stage != 2:

        if stage == 1:

            message = "A ÚLTIMA LOCAD_RA"
            color = (155, 78, 120)

        else:

            message = "A ÚLTIMA LOCADORA"
            color = cfg.NEON_MAGENTA

        sign_font = get_sign_font(
            max(1, int(7 * scale_x))
        )

        text = sign_font.render(
            message,
            True,
            color
        )

        surface.blit(
            text,
            text.get_rect(
                center=(
                    int(160 * scale_x),
                    int(8.5 * scale_y)
                )
            )
        )

 