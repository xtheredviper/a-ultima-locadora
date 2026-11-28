
import math
from pathlib import Path
from functools import lru_cache

import pygame
import settings as cfg


# PLAYER CONFIGURATION

SPRITE_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "sprites"
    / "lia.png"
)

SPRITE_WIDTH = 20
SPRITE_HEIGHT = 32

DISPLAY_WIDTH = 16
DISPLAY_HEIGHT = 24

STEP_LENGTH = 6
IDLE_INTERVAL = 1200


# ORIGINAL LIA COLOR PALETTE

PALETTE = {
    "1": (0, 0, 1),
    "2": (119, 93, 64),
    "3": (95, 73, 54),
    "4": (70, 52, 38),
    "5": (126, 34, 117),
    "6": (221, 56, 207),
    "7": (77, 222, 167),
    "8": (224, 156, 118),
    "9": (243, 244, 244),
    "A": (173, 33, 146),
    "B": (247, 54, 182),
    "C": (195, 121, 89),
    "D": (19, 178, 250),
    "E": (57, 12, 57),
    "F": (192, 166, 11),
    "G": (240, 227, 29),
    "H": (197, 35, 159),
    "I": (123, 68, 232),
    "J": (48, 91, 113),
    "K": (86, 139, 157),
    "L": (35, 68, 89),
    "M": (181, 182, 182)
}


# BACK VIEW

BACK_PIXELS = [
    ".....1243224421.....",
    "....112423224221....",
    "....141423224141....",
    "...11A14232241A11...",
    "..1B1BA144441AB1B1..",
    ".1DBB1B111111B1BBD1.",
    ".1DDBBE1BBBB1EBBDD1.",
    ".1BDDBB1BDDB1BBDDB1.",
    "1BBH1DB1BDDB1BD1BBB1",
    "1BBH1DD1BBBB1DD1HBB1",
    "1BBH16D1BAAB1D61HBB1",
    ".1AE5IB1BBBB1BI5EA1.",
    ".1811BB111111BB1181."
]


# SIDE VIEW

SIDE_PIXELS = [
    "......11.11.....",
    ".....1212211....",
    "....134444221...",
    ".....15676131...",
    ".....111111431..",
    "....1342324131..",
    "...14342324411..",
    "...14422322441..",
    "...14244442881..",
    "...14244428881..",
    "...14244428191..",
    "...142444288881.",
    "...11444428881..",
    "....1A1118CC1...",
    "...1BBBD1GG1....",
    "..1BBDDB1GG1....",
    "..1BDBBB1GG1....",
    "..1BBHDB1GG1....",
    "..1BBHDB1FF1....",
    "..1BBHDB1GG1....",
    "...1AE5B1111....",
    "...1811B1JJ1....",
    "...18C1B1JJ1....",
    "....1111KKK1....",
    ".....1KKKK1.....",
    ".....1K88K1.....",
    ".....1KKKL1.....",
    ".....1LLL1......",
    ".....19MM1......",
    ".....19MM911....",
    ".....1999991....",
    "......11111....."
]


# LOAD ORIGINAL SPRITE

@lru_cache(maxsize=1)
def load_player_sprite():

    if not SPRITE_PATH.exists():

        raise FileNotFoundError(
            f"Sprite da Lia não encontrado: {SPRITE_PATH}"
        )

    image = pygame.image.load(
        str(SPRITE_PATH)
    ).convert_alpha()

    bounds = image.get_bounding_rect()

    image = image.subsurface(
        bounds
    ).copy()

    return image


# PIXEL ART RENDERER

def paint_pixels(
    surface,
    pixels,
    offset_x=0,
    offset_y=0
):

    for y, row in enumerate(pixels):

        for x, symbol in enumerate(row):

            position = (
                x + offset_x,
                y + offset_y
            )

            if symbol == ".":

                surface.set_at(
                    position,
                    (0, 0, 0, 0)
                )

            else:

                surface.set_at(
                    position,
                    (*PALETTE[symbol], 255)
                )


# CREATE DIRECTIONAL SPRITES

@lru_cache(maxsize=1)
def create_directional_sprites():

    # Front view

    front = load_player_sprite().copy()

    if front.get_size() != (
        SPRITE_WIDTH,
        SPRITE_HEIGHT
    ):

        front = pygame.transform.scale(
            front,
            (SPRITE_WIDTH, SPRITE_HEIGHT)
        )

    # Back view

    back = front.copy()

    paint_pixels(
        back,
        BACK_PIXELS,
        offset_x=0,
        offset_y=9
    )

    # Right view

    right = pygame.Surface(
        (SPRITE_WIDTH, SPRITE_HEIGHT),
        pygame.SRCALPHA
    )

    paint_pixels(
        right,
        SIDE_PIXELS,
        offset_x=2,
        offset_y=0
    )

    # Left view

    left = pygame.transform.flip(
        right,
        True,
        False
    )

    return {
        "down": front,
        "up": back,
        "right": right,
        "left": left
    }


# SCALE PIXEL ART

def scale_sprite(sprite, width, height):

    original_width, original_height = (
        sprite.get_size()
    )

    scale = min(
        width / original_width,
        height / original_height
    )

    new_width = max(
        1,
        round(original_width * scale)
    )

    new_height = max(
        1,
        round(original_height * scale)
    )

    return pygame.transform.scale(
        sprite,
        (new_width, new_height)
    )


@lru_cache(maxsize=8)
def get_scaled_sprite(width, height):

    return scale_sprite(
        load_player_sprite(),
        width,
        height
    )


# FRONT AND BACK WALKING ANIMATION

def create_front_walk_frame(sprite, phase):

    frame = pygame.Surface(
        (SPRITE_WIDTH, SPRITE_HEIGHT),
        pygame.SRCALPHA
    )

    # Separate torso and legs

    torso = sprite.subsurface(
        (0, 0, 20, 24)
    ).copy()

    left_leg = sprite.subsurface(
        (0, 24, 10, 8)
    ).copy()

    right_leg = sprite.subsurface(
        (10, 24, 10, 8)
    ).copy()

    left_lift = 0
    right_lift = 0

    # Alternate footsteps

    if phase == 1:

        left_lift = 2

    elif phase == 3:

        right_lift = 2

    frame.blit(
        left_leg,
        (0, 24 - left_lift)
    )

    frame.blit(
        right_leg,
        (10, 24 - right_lift)
    )

    # Walking movement

    if phase in (1, 3):

        torso = pygame.transform.scale(
            torso,
            (20, 23)
        )

        frame.blit(
            torso,
            (0, 1)
        )

    else:

        frame.blit(
            torso,
            (0, 0)
        )

    return frame


# SIDE WALKING ANIMATION

def create_side_walk_frame(sprite, phase):

    if phase in (0, 2):

        return sprite.copy()

    frame = pygame.Surface(
        (SPRITE_WIDTH, SPRITE_HEIGHT),
        pygame.SRCALPHA
    )

    torso = sprite.subsurface(
        (0, 0, 20, 24)
    ).copy()

    near_leg = sprite.subsurface(
        (0, 24, 20, 8)
    ).copy()

    far_leg = near_leg.copy()

    # Darken the distant leg

    far_leg.fill(
        (170, 170, 170, 255),
        special_flags=pygame.BLEND_RGBA_MULT
    )

    # Alternate legs

    if phase == 1:

        far_x = -2
        near_x = 2

        far_lift = 2
        near_lift = 0

    else:

        far_x = 2
        near_x = -2

        far_lift = 0
        near_lift = 2

    # Far leg

    frame.blit(
        far_leg,
        (far_x, 24 - far_lift)
    )

    # Near leg

    frame.blit(
        near_leg,
        (near_x, 24 - near_lift)
    )

    # Walking movement

    torso = pygame.transform.scale(
        torso,
        (20, 23)
    )

    frame.blit(
        torso,
        (0, 1)
    )

    return frame


# NEW IDLE BREATHING ANIMATION

def create_idle_frame(sprite):

    width, height = sprite.get_size()

    # Disable breathing on miniature sprites

    if height < DISPLAY_HEIGHT:

        return sprite.copy()

    frame = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    # Find the separation between body and legs

    torso_height = round(
        height * 24 / 32
    )

    legs_height = height - torso_height

    # Preserve the original upper body

    torso = sprite.subsurface(
        (
            0,
            0,
            width,
            torso_height
        )
    ).copy()

    # Preserve the original legs

    legs = sprite.subsurface(
        (
            0,
            torso_height,
            width,
            legs_height
        )
    ).copy()

    # Keep legs and feet stationary

    frame.blit(
        legs,
        (0, torso_height)
    )

    # Move the upper body by one pixel.
    # Do not resize or compress the head.

    frame.blit(
        torso,
        (0, 1)
    )

    return frame


# BUILD ALL ANIMATION FRAMES

@lru_cache(maxsize=8)
def build_animations(width, height):

    directional_sprites = (
        create_directional_sprites()
    )

    animations = {}

    for direction, sprite in directional_sprites.items():

        # Scale the neutral sprite first

        neutral_frame = scale_sprite(
            sprite,
            width,
            height
        )

        # Create breathing after scaling

        idle_frames = [
            neutral_frame.copy(),
            create_idle_frame(neutral_frame)
        ]

        walk_frames = []

        for phase in range(4):

            if direction == "right":

                frame = create_side_walk_frame(
                    sprite,
                    phase
                )

            elif direction == "left":

                right_sprite = (
                    directional_sprites["right"]
                )

                frame = create_side_walk_frame(
                    right_sprite,
                    phase
                )

                frame = pygame.transform.flip(
                    frame,
                    True,
                    False
                )

            else:

                frame = create_front_walk_frame(
                    sprite,
                    phase
                )

            walk_frames.append(
                scale_sprite(
                    frame,
                    width,
                    height
                )
            )

        animations[direction] = {
            "idle": idle_frames,
            "walk": walk_frames
        }

    return animations


# PLAYER CLASS

class Player:

    def __init__(self, x, y):

        # Original collision rectangle

        self.rect = pygame.Rect(
            x,
            y,
            cfg.PLAYER_WIDTH,
            cfg.PLAYER_HEIGHT
        )

        self.speed = getattr(
            cfg,
            "PLAYER_SPEED",
            getattr(cfg, "SPEED", 1)
        )

        # Movement state

        self.direction = "down"
        self.moving = False

        self.walk_distance = 0
        self.last_move_at = -1000

        # Original sprite references

        self.sprite = get_scaled_sprite(
            DISPLAY_WIDTH,
            DISPLAY_HEIGHT
        )

        self.mini_sprite = get_scaled_sprite(
            cfg.PLAYER_WIDTH,
            cfg.PLAYER_HEIGHT
        )

        # Cached animation frames

        self.animations = build_animations(
            DISPLAY_WIDTH,
            DISPLAY_HEIGHT
        )

        self.mini_animations = build_animations(
            cfg.PLAYER_WIDTH,
            cfg.PLAYER_HEIGHT
        )

    # MOVEMENT AND COLLISION

    def move(self, obstacles):

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        # Horizontal movement

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:

            dx -= self.speed

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:

            dx += self.speed

        # Vertical movement

        if keys[pygame.K_w] or keys[pygame.K_UP]:

            dy -= self.speed

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:

            dy += self.speed

        # Determine facing direction

        if dx < 0:

            self.direction = "left"

        elif dx > 0:

            self.direction = "right"

        elif dy < 0:

            self.direction = "up"

        elif dy > 0:

            self.direction = "down"

        # Save previous position

        previous_x = self.rect.x
        previous_y = self.rect.y

        # Horizontal collisions

        self.rect.x += dx

        for obstacle in obstacles:

            if self.rect.colliderect(obstacle):

                self.rect.x = previous_x

                break

        # Vertical collisions

        self.rect.y += dy

        for obstacle in obstacles:

            if self.rect.colliderect(obstacle):

                self.rect.y = previous_y

                break

        # Prevent movement outside the scene

        playable_area = pygame.Rect(
            cfg.WALL_SIZE,
            cfg.WALL_SIZE,
            cfg.WIDTH - cfg.WALL_SIZE * 2,
            cfg.HEIGHT - cfg.WALL_SIZE * 2
        )

        self.rect.clamp_ip(
            playable_area
        )

        # Actual movement after collisions

        actual_dx = (
            self.rect.x - previous_x
        )

        actual_dy = (
            self.rect.y - previous_y
        )

        distance = math.hypot(
            actual_dx,
            actual_dy
        )

        self.moving = distance > 0

        if self.moving:

            self.walk_distance += distance

            self.last_move_at = (
                pygame.time.get_ticks()
            )

        else:

            self.walk_distance = 0

    # ANIMATION FRAME SELECTOR

    def get_current_frame(self, miniature=False):

        ticks = pygame.time.get_ticks()

        if miniature:

            animations = self.mini_animations

        else:

            animations = self.animations

        # Walking animation

        walking = (
            self.moving
            and ticks - self.last_move_at < 100
        )

        if walking:

            frame_index = int(
                self.walk_distance / STEP_LENGTH
            ) % 4

            return animations[
                self.direction
            ]["walk"][frame_index]

        # Static idle for miniature sprites

        if miniature:

            return animations[
                self.direction
            ]["idle"][0]

        # Slow and subtle breathing

        idle_time = max(
            0,
            ticks - self.last_move_at
        )

        frame_index = (
            idle_time // IDLE_INTERVAL
        ) % 2

        return animations[
            self.direction
        ]["idle"][frame_index]

    # PLAYER SHADOW

    def draw_shadow(self, surface):

        shadow = pygame.Surface(
            (14, 5),
            pygame.SRCALPHA
        )

        pygame.draw.ellipse(
            shadow,
            (0, 0, 0, 75),
            (0, 0, 14, 5)
        )

        surface.blit(
            shadow,
            shadow.get_rect(
                center=(
                    self.rect.centerx,
                    self.rect.bottom - 1
                )
            )
        )

    # PLAYER RENDERING

    def draw(self, surface):

        # Detect miniature surveillance display

        miniature = (
            surface.get_width() <= cfg.PLAYER_WIDTH
            and surface.get_height() <= cfg.PLAYER_HEIGHT
        )

        frame = self.get_current_frame(
            miniature=miniature
        )

        # Surveillance camera miniature

        if miniature:

            draw_rect = frame.get_rect(
                midbottom=(
                    surface.get_width() // 2,
                    surface.get_height()
                )
            )

            surface.blit(
                frame,
                draw_rect
            )

            return

        # Draw shadow

        self.draw_shadow(surface)

        # Keep feet aligned with the collision box

        draw_rect = frame.get_rect(
            midbottom=self.rect.midbottom
        )

        surface.blit(
            frame,
            draw_rect
        )
