
import math
import random
import pygame


class FilmEffects:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.random = random.Random(1895)

        self.vignette = self.create_vignette()
        self.grain_frames = self.create_grain_frames()

    # SEPIA FILTER

    def apply_sepia(self, surface):

        gray = pygame.transform.grayscale(surface)

        gray.fill(
            (220, 192, 151),
            special_flags=pygame.BLEND_RGB_MULT
        )

        gray.fill(
            (16, 12, 8),
            special_flags=pygame.BLEND_RGB_ADD
        )

        surface.blit(gray, (0, 0))

    # VIGNETTE

    def create_vignette(self):

        overlay = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        center_x = self.width / 2
        center_y = self.height / 2

        for y in range(self.height):

            for x in range(self.width):

                dx = (x - center_x) / center_x
                dy = (y - center_y) / center_y

                distance = math.hypot(dx, dy)

                darkness = max(
                    0,
                    (distance - 0.35) / 1.05
                )

                opacity = min(
                    175,
                    int(darkness ** 2 * 175)
                )

                overlay.set_at(
                    (x, y),
                    (20, 15, 10, opacity)
                )

        return overlay

    # FILM GRAIN

    def create_grain_frames(self):

        frames = []

        for _ in range(12):

            grain = pygame.Surface(
                (self.width, self.height),
                pygame.SRCALPHA
            )

            for _ in range(1000):

                x = self.random.randrange(
                    self.width
                )

                y = self.random.randrange(
                    self.height
                )

                opacity = self.random.randint(
                    12, 45
                )

                if self.random.random() < 0.5:

                    color = (239, 227, 201, opacity)

                else:

                    color = (33, 28, 21, opacity)

                grain.set_at(
                    (x, y),
                    color
                )

            frames.append(grain)

        return frames

    # ANIMATED FILM GRAIN

    def draw_grain(self, surface, damaged=False):

        ticks = pygame.time.get_ticks()

        frame_index = (
            ticks // 125
        ) % len(self.grain_frames)

        grain = self.grain_frames[
            frame_index
        ]

        surface.blit(grain, (0, 0))

        if damaged:

            second_index = (
                frame_index + 5
            ) % len(self.grain_frames)

            surface.blit(
                self.grain_frames[second_index],
                (0, 0)
            )

    # FILM SCRATCHES

    def draw_scratches(self, surface, damaged=False):

        ticks = pygame.time.get_ticks()

        generator = random.Random(
            ticks // 750
        )

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        scratch_count = 3 if damaged else 1

        for _ in range(scratch_count):

            x = generator.randint(
                8, self.width - 8
            )

            start_y = generator.randint(
                0, self.height // 3
            )

            end_y = generator.randint(
                self.height // 2,
                self.height - 1
            )

            opacity = generator.randint(
                20, 55
            )

            pygame.draw.line(
                overlay,
                (239, 227, 201, opacity),
                (x, start_y),
                (x, end_y),
                1
            )

        surface.blit(overlay, (0, 0))

    # SOFT EXPOSURE VARIATION

    def apply_exposure(self, surface):

        ticks = pygame.time.get_ticks()

        variation = int(
            (math.sin(ticks / 900) + 1) * 5
        )

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill(
            (33, 28, 21, variation)
        )

        surface.blit(overlay, (0, 0))

    # FILM DAMAGE

    def apply_damage(self, surface):

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill(
            (33, 25, 17, 45)
        )

        surface.blit(overlay, (0, 0))

        # Darkened film edges

        pygame.draw.rect(
            surface,
            (42, 33, 24),
            surface.get_rect(),
            5
        )

    # COMPLETE EFFECT

    def apply(self, surface, damaged=False):

        self.apply_sepia(surface)

        self.apply_exposure(surface)

        self.draw_grain(
            surface,
            damaged
        )

        self.draw_scratches(
            surface,
            damaged
        )

        surface.blit(
            self.vignette,
            (0, 0)
        )

        if damaged:

            self.apply_damage(surface)
