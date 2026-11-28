
import random
import pygame


class SurveillanceEffects:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.random = random.Random(1984)

        self.static_frames = self.create_static_frames()

        self.player_layer = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

        self.overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

    # MONOCHROMATIC PLAYER

    def draw_player(self, surface, player):

        self.player_layer.fill((0, 0, 0, 0))

        player.draw(self.player_layer)

        gray = pygame.transform.grayscale(
            self.player_layer
        )

        gray.fill(
            (175, 190, 175),
            special_flags=pygame.BLEND_RGB_MULT
        )

        surface.blit(gray, (0, 0))

    # CRT STATIC

    def create_static_frames(self):

        frames = []

        colors = [
            (17, 22, 20),
            (48, 58, 53),
            (80, 90, 77),
            (129, 136, 123),
            (173, 179, 166)
        ]

        for _ in range(10):

            frame = pygame.Surface(
                (68, 48)
            )

            frame.fill((48, 58, 53))

            for _ in range(650):

                x = self.random.randrange(68)
                y = self.random.randrange(48)

                color = self.random.choice(
                    colors
                )

                pygame.draw.rect(
                    frame,
                    color,
                    (x, y, 2, 1)
                )

            frames.append(frame)

        return frames

    def draw_static(self, surface, rect):

        ticks = pygame.time.get_ticks()

        index = (
            ticks // 220
        ) % len(self.static_frames)

        frame = self.static_frames[index]

        scaled = pygame.transform.scale(
            frame,
            rect.size
        )

        surface.blit(
            scaled,
            rect.topleft
        )

    # CRT SCANLINES

    def draw_scanlines(self, surface, rect):

        lines = pygame.Surface(
            rect.size,
            pygame.SRCALPHA
        )

        for y in range(0, rect.height, 2):

            pygame.draw.line(
                lines,
                (17, 22, 20, 38),
                (0, y),
                (rect.width - 1, y)
            )

        surface.blit(
            lines,
            rect.topleft
        )

    # TRACKING NOISE

    def draw_tracking(
        self,
        surface,
        rect,
        damaged=False
    ):

        ticks = pygame.time.get_ticks()

        y = (
            ticks // 65
        ) % rect.height

        overlay = pygame.Surface(
            rect.size,
            pygame.SRCALPHA
        )

        opacity = 36 if damaged else 15

        pygame.draw.rect(
            overlay,
            (173, 179, 166, opacity),
            (0, y, rect.width, 3)
        )

        surface.blit(
            overlay,
            rect.topleft
        )

    # ROOM DETERIORATION

    def apply_room_damage(self, surface):

        self.overlay.fill(
            (17, 22, 20, 38)
        )

        surface.blit(
            self.overlay,
            (0, 0)
        )

    # COMPLETE SCREEN EFFECT

    def apply_screen(
        self,
        surface,
        rect,
        damaged=False
    ):

        self.draw_scanlines(
            surface,
            rect
        )

        self.draw_tracking(
            surface,
            rect,
            damaged
        )
