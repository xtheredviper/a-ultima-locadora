
import math
import random
import pygame

import settings as cfg


# TRANSITION DURATIONS

DURATIONS = {
    "film": 3500,
    "vhs": 3000,
    "surveillance": 3500
}


class Transition:

    def __init__(self):

        self.kind = None
        self.started_at = 0

        self.sx = 1
        self.sy = 1
        self.scale = 1

        self.fonts = {}

        self.fade_layer = None
        self.effects_layer = None

    # ========================================
    # TRANSITION CONTROL
    # ========================================

    @property
    def active(self):

        return self.kind is not None

    @property
    def elapsed(self):

        return (
            pygame.time.get_ticks()
            - self.started_at
        )

    def start(self, kind):

        if kind not in DURATIONS:

            raise ValueError(
                f"Unknown transition: {kind}"
            )

        self.kind = kind
        self.started_at = pygame.time.get_ticks()

    def finished(self):

        if not self.active:
            return True

        return self.elapsed >= DURATIONS[self.kind]

    def clear(self):

        self.kind = None
        self.started_at = 0

    # ========================================
    # HIGH-RESOLUTION RENDERING
    # ========================================

    def prepare_resolution(self, surface):

        width, height = surface.get_size()

        self.sx = width / cfg.WIDTH
        self.sy = height / cfg.HEIGHT

        self.scale = min(
            self.sx,
            self.sy
        )

        # Recreate layers only when necessary

        if (
            self.fade_layer is None
            or self.fade_layer.get_size() != (width, height)
        ):

            self.fade_layer = pygame.Surface(
                (width, height),
                pygame.SRCALPHA
            )

            self.effects_layer = pygame.Surface(
                (width, height),
                pygame.SRCALPHA
            )

    # COORDINATE CONVERSION

    def point(self, x, y):

        return (
            round(x * self.sx),
            round(y * self.sy)
        )

    def rect(self, x, y, width, height):

        return pygame.Rect(
            round(x * self.sx),
            round(y * self.sy),
            round(width * self.sx),
            round(height * self.sy)
        )

    def stroke(self, width):

        if width == 0:
            return 0

        return max(
            1,
            round(width * self.scale)
        )

    # ========================================
    # HIGH-RESOLUTION DRAWING HELPERS
    # ========================================

    def draw_rect(
        self, surface, color,
        x, y, width, height, border=0
    ):

        pygame.draw.rect(
            surface,
            color,
            self.rect(x, y, width, height),
            self.stroke(border)
        )

    def draw_line(
        self, surface, color,
        start, end, width=1
    ):

        pygame.draw.line(
            surface,
            color,
            self.point(*start),
            self.point(*end),
            self.stroke(width)
        )

    def draw_circle(
        self, surface, color,
        center, radius, border=0
    ):

        pygame.draw.circle(
            surface,
            color,
            self.point(*center),
            max(1, round(radius * self.scale)),
            self.stroke(border)
        )

    def draw_polygon(
        self, surface, color,
        points, border=0
    ):

        scaled_points = [
            self.point(x, y)
            for x, y in points
        ]

        pygame.draw.polygon(
            surface,
            color,
            scaled_points,
            self.stroke(border)
        )

    # ========================================
    # HIGH-RESOLUTION FONTS
    # ========================================

    def get_font(
        self, family, size,
        bold=False, italic=False
    ):

        scaled_size = max(
            1,
            round(size * self.scale)
        )

        key = (
            family,
            scaled_size,
            bold,
            italic
        )

        if key not in self.fonts:

            self.fonts[key] = pygame.font.SysFont(
                family,
                scaled_size,
                bold=bold,
                italic=italic
            )

        return self.fonts[key]

    def draw_centered(
        self, surface, message,
        family, size, color, y,
        bold=False, italic=False
    ):

        font = self.get_font(
            family,
            size,
            bold,
            italic
        )

        text = font.render(
            message,
            True,
            color
        )

        surface.blit(
            text,
            text.get_rect(
                center=self.point(
                    cfg.WIDTH / 2,
                    y
                )
            )
        )

    def draw_text(
        self, surface, message,
        family, size, color,
        x, y, bold=False
    ):

        font = self.get_font(
            family,
            size,
            bold
        )

        text = font.render(
            message,
            True,
            color
        )

        surface.blit(
            text,
            self.point(x, y)
        )

    # ========================================
    # FADE TO BLACK
    # ========================================

    def draw_fade(self, surface):

        remaining = (
            DURATIONS[self.kind]
            - self.elapsed
        )

        fade_duration = 300

        if remaining >= fade_duration:
            return

        progress = 1 - (
            remaining / fade_duration
        )

        opacity = max(
            0,
            min(255, int(progress * 255))
        )

        self.fade_layer.fill(
            (8, 8, 8, opacity)
        )

        surface.blit(
            self.fade_layer,
            (0, 0)
        )

    # ========================================
    # CARTRIDGE ONE - SILENT CINEMA
    # ========================================

    def draw_film_grain(self, surface, elapsed):

        rng = random.Random(
            elapsed // 130
        )

        self.effects_layer.fill(
            (0, 0, 0, 0)
        )

        # Fine film grain

        for _ in range(800):

            x = rng.randrange(cfg.WIDTH)
            y = rng.randrange(cfg.HEIGHT)

            opacity = rng.randint(10, 32)

            if rng.random() < 0.5:

                color = (20, 15, 10, opacity)

            else:

                color = (239, 227, 201, opacity)

            self.draw_rect(
                self.effects_layer,
                color,
                x, y,
                0.5, 0.5
            )

        # Fine vertical scratches

        for x in (23, 279):

            offset = rng.randint(-2, 2)

            self.draw_line(
                self.effects_layer,
                (239, 227, 201, 38),
                (x + offset, 0),
                (x + offset + 1, cfg.HEIGHT),
                0.5
            )

        surface.blit(
            self.effects_layer,
            (0, 0)
        )

    # FILM COUNTDOWN

    def draw_countdown(self, surface, elapsed):

        background = (176, 154, 116)
        dark = (73, 60, 44)
        shadow = (128, 107, 78)

        surface.fill(background)

        cx = cfg.WIDTH // 2
        cy = cfg.HEIGHT // 2

        # Rotating film leader

        progress = (
            elapsed % 850
        ) / 850

        angle = progress * math.tau

        points = [(cx, cy)]

        for i in range(121):

            a = (
                -math.pi / 2
                + angle * i / 120
            )

            points.append((
                cx + 220 * math.cos(a),
                cy + 220 * math.sin(a)
            ))

        if progress > 0:

            self.draw_polygon(
                surface,
                (155, 134, 100),
                points
            )

        # Crosshair

        self.draw_line(
            surface, shadow,
            (cx, 0),
            (cx, cfg.HEIGHT),
            0.6
        )

        self.draw_line(
            surface, shadow,
            (0, cy),
            (cfg.WIDTH, cy),
            0.6
        )

        # Circular border

        self.draw_circle(
            surface, dark,
            (cx, cy), 84, 1.4
        )

        self.draw_circle(
            surface, dark,
            (cx, cy), 76, 0.7
        )

        # High-resolution countdown number

        number = max(
            1,
            3 - elapsed // 850
        )

        self.draw_centered(
            surface,
            str(number),
            "georgia",
            88,
            (33, 28, 21),
            cy
        )

        # Film strip edges

        self.draw_rect(
            surface, dark,
            0, 0, 10, cfg.HEIGHT
        )

        self.draw_rect(
            surface, dark,
            cfg.WIDTH - 10, 0,
            10, cfg.HEIGHT
        )

        for y in range(5, cfg.HEIGHT, 15):

            self.draw_rect(
                surface, background,
                2, y, 5, 8
            )

            self.draw_rect(
                surface, background,
                cfg.WIDTH - 7, y, 5, 8
            )

    # SILENT CINEMA TITLE CARD

    def draw_film_title(self, surface):

        background = (33, 28, 21)
        border = (176, 154, 116)
        ivory = (239, 227, 201)

        surface.fill(background)

        # Double frame

        self.draw_rect(
            surface, border,
            16, 32,
            cfg.WIDTH - 32,
            cfg.HEIGHT - 64,
            border=1.5
        )

        self.draw_rect(
            surface,
            (128, 107, 78),
            20, 36,
            cfg.WIDTH - 40,
            cfg.HEIGHT - 72,
            border=0.5
        )

        cx = cfg.WIDTH // 2

        # Decorative ornaments

        for y in (68, 173):

            self.draw_line(
                surface, border,
                (cx - 60, y),
                (cx - 10, y),
                0.5
            )

            self.draw_line(
                surface, border,
                (cx + 10, y),
                (cx + 60, y),
                0.5
            )

            self.draw_polygon(
                surface,
                border,
                [
                    (cx - 7, y),
                    (cx, y - 3),
                    (cx + 7, y),
                    (cx, y + 3)
                ],
                border=0.7
            )

        self.draw_centered(
            surface,
            "CARTUCHO I",
            "consolas",
            9,
            border,
            93
        )

        self.draw_centered(
            surface,
            "O Relógio Faminto",
            "georgia",
            20,
            ivory,
            122,
            italic=True
        )

    def draw_film(self, surface):

        elapsed = self.elapsed

        if elapsed < 2550:

            self.draw_countdown(
                surface,
                elapsed
            )

        else:

            self.draw_film_title(surface)

        self.draw_film_grain(
            surface,
            elapsed
        )

    # ========================================
    # CARTRIDGE TWO - VHS
    # ========================================

    def draw_vhs_noise(self, surface, elapsed):

        rng = random.Random(
            elapsed // 160
        )

        colors = [
            (48, 59, 58),
            (65, 81, 77),
            (83, 100, 95),
            (101, 115, 108)
        ]

        for _ in range(1100):

            x = rng.randrange(cfg.WIDTH)
            y = rng.randrange(cfg.HEIGHT)

            length = rng.randint(2, 9)

            self.draw_rect(
                surface,
                rng.choice(colors),
                x, y,
                length, 0.6
            )

    # VHS TRACKING

    def draw_vhs_tracking(self, surface, elapsed):

        self.effects_layer.fill(
            (0, 0, 0, 0)
        )

        y = int(
            (elapsed / 12)
            % (cfg.HEIGHT + 20)
        ) - 10

        for i in range(15):

            alpha = max(
                0,
                30 - abs(i - 7) * 4
            )

            self.draw_line(
                self.effects_layer,
                (209, 203, 187, alpha),
                (0, y + i),
                (cfg.WIDTH, y + i),
                0.8
            )

        surface.blit(
            self.effects_layer,
            (0, 0)
        )

    # VHS SCANLINES

    def draw_vhs_scanlines(self, surface):

        self.effects_layer.fill(
            (0, 0, 0, 0)
        )

        for y in range(0, cfg.HEIGHT, 2):

            self.draw_line(
                self.effects_layer,
                (17, 22, 20, 30),
                (0, y),
                (cfg.WIDTH, y),
                0.4
            )

        surface.blit(
            self.effects_layer,
            (0, 0)
        )

    # COMPLETE VHS TRANSITION

    def draw_vhs(self, surface):

        elapsed = self.elapsed

        background = (40, 47, 48)
        text_color = (209, 203, 187)
        faded = (119, 147, 141)

        surface.fill(background)

        self.draw_vhs_noise(
            surface,
            elapsed
        )

        self.draw_vhs_tracking(
            surface,
            elapsed
        )

        self.draw_vhs_scanlines(surface)

        # Playback indicator

        if elapsed >= 450:

            self.draw_text(
                surface,
                "PLAY",
                "consolas",
                11,
                text_color,
                16, 16
            )

            self.draw_polygon(
                surface,
                text_color,
                [
                    (49, 17),
                    (49, 26),
                    (56, 21)
                ]
            )

        # Searching for signal

        if elapsed < 1200:

            dots = "." * (
                1 + elapsed // 300 % 3
            )

            self.draw_centered(
                surface,
                f"TRACKING{dots}",
                "consolas",
                11,
                faded,
                120
            )

        else:

            self.draw_rect(
                surface,
                background,
                25, 90, 270, 60
            )

            self.draw_centered(
                surface,
                "CARTUCHO II",
                "consolas",
                9,
                faded,
                105
            )

            self.draw_centered(
                surface,
                "A CHAMADA",
                "consolas",
                20,
                text_color,
                126,
                bold=True
            )

        # Tape counter

        font = self.get_font(
            "consolas", 11
        )

        counter = font.render(
            "SP  00:00:00",
            True,
            text_color
        )

        surface.blit(
            counter,
            (
                surface.get_width()
                - counter.get_width()
                - round(16 * self.sx),

                round(
                    (cfg.HEIGHT - 25)
                    * self.sy
                )
            )
        )

    # ========================================
    # CARTRIDGE THREE - SURVEILLANCE
    # ========================================

    def draw_terminal_frame(self, surface):

        self.draw_rect(
            surface,
            (48, 58, 53),
            10, 10, 300, 220,
            border=0.6
        )

        # Terminal grid

        for x in range(20, 310, 20):

            self.draw_line(
                surface,
                (23, 30, 25),
                (x, 35),
                (x, 220),
                0.5
            )

        for y in range(40, 221, 20):

            self.draw_line(
                surface,
                (23, 30, 25),
                (15, y),
                (305, y),
                0.5
            )

    # SYSTEM BOOT

    def draw_surveillance(self, surface):

        elapsed = self.elapsed

        black = (17, 22, 20)
        steel = (129, 136, 123)
        pale = (173, 179, 166)
        red = (194, 124, 124)

        surface.fill(black)

        self.draw_terminal_frame(surface)

        # System header

        self.draw_circle(
            surface,
            (140, 56, 56),
            (23, 23),
            3
        )

        self.draw_text(
            surface,
            "SYSTEM ONLINE",
            "consolas",
            11,
            pale,
            32, 17
        )

        self.draw_line(
            surface,
            steel,
            (16, 34),
            (304, 34),
            0.5
        )

        # Progressive boot messages

        messages = [
            (250, "INITIALIZING SURVEILLANCE..."),
            (650, "CONNECTING CHANNELS..."),
            (1050, "SUBJECT DETECTED."),
            (1450, "SUBJECT: LIA"),
            (1850, "IDENTITY REGISTERED."),
            (2200, "MONITORING AUTHORIZED.")
        ]

        for i, (delay, message) in enumerate(messages):

            if elapsed < delay:
                continue

            color = red if i == 5 else pale

            self.draw_text(
                surface,
                message,
                "consolas",
                11,
                color,
                22,
                45 + i * 15
            )

        # Loading bar

        progress = min(
            1,
            elapsed / 2400
        )

        self.draw_rect(
            surface,
            steel,
            22, 147, 276, 9,
            border=0.6
        )

        self.draw_rect(
            surface,
            steel,
            24, 149,
            272 * progress,
            5
        )

        # Cartridge title

        if elapsed >= 2400:

            self.draw_centered(
                surface,
                "O OBSERVADOR",
                "consolas",
                20,
                pale,
                183,
                bold=True
            )

            self.draw_centered(
                surface,
                "YOU ARE WATCHED.",
                "consolas",
                11,
                red,
                209
            )

        else:

            self.draw_centered(
                surface,
                f"LOADING: {int(progress * 100)}%",
                "consolas",
                9,
                steel,
                170
            )

    # ========================================
    # MAIN TRANSITION RENDERER
    # ========================================

    def draw(self, surface):

        if not self.active:
            return

        # Use the actual resolution of the window

        self.prepare_resolution(surface)

        if self.kind == "film":

            self.draw_film(surface)

        elif self.kind == "vhs":

            self.draw_vhs(surface)

        elif self.kind == "surveillance":

            self.draw_surveillance(surface)

        self.draw_fade(surface)
