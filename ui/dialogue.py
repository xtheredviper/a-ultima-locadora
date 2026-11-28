
import pygame
import settings as cfg

from ui.theme import get_theme


class Dialogue:

    def __init__(self):

        self.active = False
        self.messages = []
        self.index = 0
        self.speaker = "Lia"

        self.scale = cfg.SCALE

        # Standard fonts

        self.font = pygame.font.SysFont(
            "consolas",
            10 * self.scale
        )

        self.name_font = pygame.font.SysFont(
            "consolas",
            12 * self.scale,
            bold=True
        )

        self.hint_font = pygame.font.SysFont(
            "consolas",
            8 * self.scale
        )

        # Silent cinema typography

        self.film_font = pygame.font.SysFont(
            "georgia",
            16 * self.scale,
            italic=True
        )

    # START DIALOGUE

    def start(self, messages, speaker="Lia"):

        self.messages = messages
        self.speaker = speaker
        self.index = 0

        self.active = bool(messages)

    # ADVANCE DIALOGUE

    def advance(self):

        if not self.active:
            return

        self.index += 1

        if self.index >= len(self.messages):

            self.active = False

    # TEXT WRAPPING

    def wrap_text(self, message, max_width, font=None):

        if font is None:

            font = self.font

        lines = []

        for paragraph in message.split("\n"):

            current_line = ""

            for word in paragraph.split():

                test_line = (
                    current_line + " " + word
                ).strip()

                if font.size(test_line)[0] <= max_width:

                    current_line = test_line

                else:

                    if current_line:

                        lines.append(current_line)

                    current_line = word

            lines.append(current_line)

        return lines

    # CINEMATIC ORNAMENT

    def draw_ornament(self, surface, cx, y, color):

        s = self.scale

        pygame.draw.line(
            surface,
            color,
            (cx - 75 * s, y),
            (cx - 16 * s, y),
            max(1, s // 2)
        )

        pygame.draw.line(
            surface,
            color,
            (cx + 16 * s, y),
            (cx + 75 * s, y),
            max(1, s // 2)
        )

        pygame.draw.polygon(
            surface,
            color,
            [
                (cx - 10 * s, y),
                (cx, y - 4 * s),
                (cx + 10 * s, y),
                (cx, y + 4 * s)
            ],
            max(1, s // 2)
        )

    # SILENT FILM INTERTITLE

    def draw_intertitle(self, surface):

        s = self.scale

        width, height = surface.get_size()

        theme = get_theme("film")

        message = self.messages[self.index]

        # Darken the world behind the intertitle

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill((10, 8, 6, 185))

        surface.blit(overlay, (0, 0))

        # Intertitle panel

        panel = pygame.Rect(
            12 * s,
            38 * s,
            width - 24 * s,
            height - 76 * s
        )

        pygame.draw.rect(
            surface,
            (21, 18, 14),
            panel
        )

        pygame.draw.rect(
            surface,
            theme["border"],
            panel,
            s
        )

        # Inner decorative border

        inner = panel.inflate(
            -8 * s,
            -8 * s
        )

        pygame.draw.rect(
            surface,
            (128, 107, 78),
            inner,
            max(1, s // 2)
        )

        # Decorative corners

        for x, y, dx, dy in [
            (inner.left, inner.top, 1, 1),
            (inner.right, inner.top, -1, 1),
            (inner.left, inner.bottom, 1, -1),
            (inner.right, inner.bottom, -1, -1)
        ]:

            points = [
                (x, y + dy * 13 * s),
                (x, y),
                (x + dx * 13 * s, y)
            ]

            pygame.draw.lines(
                surface,
                theme["border"],
                False,
                points,
                s
            )

        # Upper and lower ornaments

        self.draw_ornament(
            surface,
            panel.centerx,
            panel.top + 22 * s,
            theme["border"]
        )

        self.draw_ornament(
            surface,
            panel.centerx,
            panel.bottom - 24 * s,
            theme["border"]
        )

        # Wrap cinematic text

        text_font = self.film_font

        lines = self.wrap_text(
            message,
            panel.width - 48 * s,
            text_font
        )

        line_height = (
            text_font.get_linesize() + 3 * s
        )

        total_height = len(lines) * line_height

        # Center the dialogue

        start_y = (
            panel.centery
            - total_height // 2
        )

        for i, line in enumerate(lines):

            text = text_font.render(
                line,
                True,
                theme["text"]
            )

            rect = text.get_rect(
                midtop=(
                    panel.centerx,
                    start_y + i * line_height
                )
            )

            surface.blit(text, rect)

        # Continue hint

        hint = self.hint_font.render(
            "[E] Continuar",
            True,
            theme["hint"]
        )

        surface.blit(
            hint,
            (
                panel.right - 9 * s - hint.get_width(),
                panel.bottom - 8 * s - hint.get_height()
            )
        )

    # STANDARD DIALOGUE

    def draw_standard(self, surface, stage=None):

        theme = get_theme(stage)

        s = self.scale

        width, height = surface.get_size()

        margin = 8 * s
        padding = 8 * s

        message = self.messages[self.index]

        max_width = (
            width
            - margin * 2
            - padding * 2
        )

        lines = self.wrap_text(
            message,
            max_width
        )

        line_height = (
            self.font.get_linesize()
            + 2 * s
        )

        # Character name

        name = self.name_font.render(
            self.speaker.upper(),
            True,
            theme["name"]
        )

        hint = self.hint_font.render(
            "[E] Continuar",
            True,
            theme["hint"]
        )

        # Dynamic dialogue height

        box_height = max(
            65 * s,
            padding * 2
            + name.get_height()
            + 12 * s
            + len(lines) * line_height
            + hint.get_height()
        )

        box = pygame.Rect(
            margin,
            height - box_height - margin,
            width - margin * 2,
            box_height
        )

        # Neon glow

        if stage in (0, 3):

            glow = pygame.Surface(
                surface.get_size(),
                pygame.SRCALPHA
            )

            for spread, opacity in (
                (5, 12),
                (3, 22),
                (1, 35)
            ):

                outer_box = box.inflate(
                    spread * s * 2,
                    spread * s * 2
                )

                pygame.draw.rect(
                    glow,
                    (*theme["border"], opacity),
                    outer_box,
                    max(1, s)
                )

            surface.blit(glow, (0, 0))

        # Shadow

        pygame.draw.rect(
            surface,
            theme["shadow"],
            box.move(2 * s, 2 * s)
        )

        # Background

        pygame.draw.rect(
            surface,
            theme["background"],
            box
        )

        # Border

        pygame.draw.rect(
            surface,
            theme["border"],
            box,
            s
        )

        # Character name

        surface.blit(
            name,
            (
                box.x + padding,
                box.y + padding
            )
        )

        # Separator

        separator_y = (
            box.y
            + padding
            + name.get_height()
            + 3 * s
        )

        pygame.draw.line(
            surface,
            theme["border"],
            (
                box.x + padding,
                separator_y
            ),
            (
                box.right - padding,
                separator_y
            ),
            s
        )

        # Dialogue text

        text_y = separator_y + 5 * s

        for i, line in enumerate(lines):

            text = self.font.render(
                line,
                True,
                theme["text"]
            )

            surface.blit(
                text,
                (
                    box.x + padding,
                    text_y + i * line_height
                )
            )

        # Continue hint

        surface.blit(
            hint,
            (
                box.right
                - padding
                - hint.get_width(),

                box.bottom
                - padding
                - hint.get_height()
            )
        )

    # MAIN DIALOGUE RENDERER

    def draw(self, surface, stage=None):

        if not self.active:
            return

        # Clock dialogue becomes an intertitle

        if (
            stage == "film"
            and self.speaker == "Relógio"
        ):

            self.draw_intertitle(surface)

        else:

            self.draw_standard(
                surface,
                stage
            )
