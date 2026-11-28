
import math
import random
import pygame


class VHSEffects:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.random = random.Random(1985)

        self.scanlines = self.create_scanlines()
        self.noise_frames = self.create_noise_frames()

    # DESATURATION

    def desaturate(self, surface, damaged=False):

        gray = pygame.transform.grayscale(surface)

        opacity = 135 if damaged else 75

        gray.set_alpha(opacity)

        surface.blit(gray, (0, 0))

    # FADED COLORS

    def apply_faded_colors(self, surface):

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill((190, 181, 158, 16))

        surface.blit(overlay, (0, 0))

    # SCANLINES

    def create_scanlines(self):

        overlay = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        for y in range(0, self.height, 2):

            pygame.draw.line(
                overlay,
                (40, 47, 48, 18),
                (0, y),
                (self.width - 1, y)
            )

        return overlay

    # ANALOG NOISE

    def create_noise_frames(self):

        frames = []

        for _ in range(10):

            noise = pygame.Surface(
                (self.width, self.height),
                pygame.SRCALPHA
            )

            for _ in range(350):

                x = self.random.randrange(
                    self.width
                )

                y = self.random.randrange(
                    self.height
                )

                opacity = self.random.randint(
                    10, 30
                )

                if self.random.random() < 0.5:

                    color = (209, 203, 187, opacity)

                else:

                    color = (40, 47, 48, opacity)

                noise.set_at((x, y), color)

            frames.append(noise)

        return frames

    def draw_noise(self, surface, damaged=False):

        ticks = pygame.time.get_ticks()

        index = (
            ticks // 150
        ) % len(self.noise_frames)

        surface.blit(
            self.noise_frames[index],
            (0, 0)
        )

        if damaged:

            second_index = (
                index + 3
            ) % len(self.noise_frames)

            surface.blit(
                self.noise_frames[second_index],
                (0, 0)
            )

    # VHS TRACKING BAND

    def draw_tracking_band(
        self,
        surface,
        damaged=False
    ):

        ticks = pygame.time.get_ticks()

        y = int(
            (ticks / 55)
            % (self.height + 20)
        ) - 10

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        opacity = 28 if damaged else 12

        for i in range(10):

            strength = max(
                0,
                opacity - abs(i - 5) * 4
            )

            pygame.draw.line(
                overlay,
                (209, 203, 187, strength),
                (0, y + i),
                (self.width - 1, y + i)
            )

        surface.blit(overlay, (0, 0))

    # HORIZONTAL DISTORTION

    def draw_distortion(
        self,
        surface,
        damaged=False
    ):

        ticks = pygame.time.get_ticks()

        interval = 2800 if damaged else 6000

        phase = ticks % interval

        if phase >= 450:
            return

        generator = random.Random(
            ticks // interval
        )

        y = generator.randint(
            25,
            self.height - 25
        )

        strip_height = 7 if damaged else 4

        strip = surface.subsurface(
            pygame.Rect(
                0,
                y,
                self.width,
                strip_height
            )
        ).copy()

        offset = 3 if damaged else 1

        strip.set_alpha(
            90 if damaged else 45
        )

        surface.blit(
            strip,
            (offset, y)
        )

    # FLUORESCENT LIGHT

    def apply_exposure(self, surface):

        ticks = pygame.time.get_ticks()

        opacity = int(
            (math.sin(ticks / 1100) + 1) * 4
        )

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill(
            (40, 47, 48, opacity)
        )

        surface.blit(overlay, (0, 0))

    # TAPE DAMAGE

    def apply_damage(self, surface):

        surface.fill(
            (205, 220, 210),
            special_flags=pygame.BLEND_RGB_MULT
        )

    # COMPLETE VHS EFFECT

    def apply(self, surface, damaged=False):

        self.desaturate(
            surface,
            damaged
        )

        self.apply_faded_colors(surface)

        self.apply_exposure(surface)

        self.draw_noise(
            surface,
            damaged
        )

        self.draw_tracking_band(
            surface,
            damaged
        )

        self.draw_distortion(
            surface,
            damaged
        )

        surface.blit(
            self.scanlines,
            (0, 0)
        )

        if damaged:

            self.apply_damage(surface)
