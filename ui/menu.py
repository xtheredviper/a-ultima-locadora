import math
import pygame
import settings as cfg


# ========================================
# OFFICIAL COLOR PALETTE
# ========================================

MIDNIGHT = (16, 13, 28)
DEEP_VIOLET = (37, 22, 62)
PURPLE = (153, 69, 255)
MAGENTA = (255, 71, 166)
CYAN = (69, 229, 233)
WHITE = (241, 233, 255)

MUTED_TEXT = (190, 174, 218)
DARK_PURPLE = (55, 29, 85)


# ========================================
# MAIN MENU
# ========================================

class MainMenu:

    def __init__(self, window):

        self.window = window

        self.width, self.height = window.get_size()

        self.scale = self.width / cfg.WIDTH

        self.clock = pygame.time.Clock()

        self.options = [
            "NOVO JOGO",
            "CONTROLES",
            "CRÉDITOS",
            "SAIR"
        ]

        self.selected = 0
        self.screen = "main"

        # HIGH-RESOLUTION FONTS

        self.title_font = pygame.font.SysFont(
            "arial",
            int(27 * self.scale),
            bold=True,
            italic=True
        )

        self.logo_font = pygame.font.SysFont(
            "arial",
            int(32 * self.scale),
            bold=True,
            italic=True
        )

        self.menu_font = pygame.font.SysFont(
            "consolas",
            int(11 * self.scale),
            bold=True
        )

        self.small_font = pygame.font.SysFont(
            "consolas",
            int(7 * self.scale)
        )

        self.body_font = pygame.font.SysFont(
            "consolas",
            int(9 * self.scale)
        )

        # CREDITS FONTS

        self.credit_role_font = pygame.font.SysFont(
            "consolas",
            int(7 * self.scale),
            bold=True
        )

        self.credit_name_font = pygame.font.SysFont(
            "consolas",
            int(10 * self.scale),
            bold=True
        )

        self.credit_detail_font = pygame.font.SysFont(
            "consolas",
            int(7 * self.scale)
        )

        # BACKGROUND AND CRT EFFECTS

        self.background = self.create_background()

        self.scanlines = self.create_scanlines()

        self.buttons = [
            self.scaled_rect(
                93, 138 + i * 20, 134, 19
            )
            for i in range(len(self.options))
        ]

    # ====================================
    # COORDINATE CONVERSION
    # ====================================

    def point(self, x, y):

        return (
            int(x * self.scale),
            int(y * self.scale)
        )

    def scaled_rect(self, x, y, width, height):

        return pygame.Rect(
            int(x * self.scale),
            int(y * self.scale),
            int(width * self.scale),
            int(height * self.scale)
        )

    # ====================================
    # BACKGROUND
    # ====================================

    def create_background(self):

        surface = pygame.Surface(
            (cfg.WIDTH, cfg.HEIGHT)
        )

        # Vertical gradient

        for y in range(cfg.HEIGHT):

            factor = y / (cfg.HEIGHT - 1)

            color = tuple(
                int(
                    MIDNIGHT[i]
                    + (DEEP_VIOLET[i] - MIDNIGHT[i])
                    * factor
                )
                for i in range(3)
            )

            pygame.draw.line(
                surface,
                color,
                (0, y),
                (cfg.WIDTH - 1, y)
            )

        # Retro perspective grid

        horizon = (160, 132)

        for i in range(-7, 8):

            pygame.draw.line(
                surface,
                DARK_PURPLE,
                horizon,
                (160 + i * 65, 240)
            )

        for y in (
            136, 141, 147, 155,
            166, 181, 202, 239
        ):

            pygame.draw.line(
                surface,
                DARK_PURPLE,
                (0, y),
                (320, y)
            )

        return pygame.transform.scale(
            surface,
            self.window.get_size()
        )

    # ====================================
    # CRT EFFECT
    # ====================================

    def create_scanlines(self):

        overlay = pygame.Surface(
            self.window.get_size(),
            pygame.SRCALPHA
        )

        for y in range(
            0,
            self.height,
            max(2, int(self.scale * 2))
        ):

            pygame.draw.line(
                overlay,
                (0, 0, 0, 22),
                (0, y),
                (self.width, y)
            )

        return overlay

    # ====================================
    # TEXT RENDERING
    # ====================================

    def draw_text(
        self,
        message,
        font,
        color,
        x,
        y
    ):

        text = font.render(
            message,
            True,
            color
        )

        rect = text.get_rect(
            center=self.point(x, y)
        )

        self.window.blit(text, rect)

    # ====================================
    # NEON TEXT
    # ====================================

    def draw_neon_text(
        self,
        message,
        font,
        color,
        x,
        y
    ):

        glow = font.render(
            message,
            True,
            color
        )

        center = self.point(x, y)

        # Soft external glow

        for radius, opacity in (
            (5, 12),
            (3, 25),
            (1, 45)
        ):

            glow_layer = glow.copy()

            glow_layer.set_alpha(opacity)

            offset = int(
                radius * self.scale
            )

            for dx, dy in (
                (-offset, 0),
                (offset, 0),
                (0, -offset),
                (0, offset)
            ):

                rect = glow_layer.get_rect(
                    center=(
                        center[0] + dx,
                        center[1] + dy
                    )
                )

                self.window.blit(
                    glow_layer,
                    rect
                )

        # Purple offset shadow

        self.draw_text(
            message,
            font,
            PURPLE,
            x + 1,
            y + 1
        )

        # Main text

        self.draw_text(
            message,
            font,
            color,
            x,
            y
        )

    # ====================================
    # NEON FRAME
    # ====================================

    def draw_neon_frame(self, rect, color):

        glow = pygame.Surface(
            self.window.get_size(),
            pygame.SRCALPHA
        )

        for spread, opacity in (
            (10, 8),
            (6, 18),
            (3, 32)
        ):

            distance = int(
                spread * self.scale
            )

            outer_rect = rect.inflate(
                distance,
                distance
            )

            pygame.draw.rect(
                glow,
                (*color, opacity),
                outer_rect,
                max(1, int(2 * self.scale)),
                border_radius=int(5 * self.scale)
            )

        self.window.blit(glow, (0, 0))

        pygame.draw.rect(
            self.window,
            color,
            rect,
            max(1, int(self.scale)),
            border_radius=int(4 * self.scale)
        )

    # ====================================
    # VHS INDICATORS
    # ====================================

    def draw_vhs_interface(self):

        ticks = pygame.time.get_ticks()

        # Slow and subtle pulse

        pulse = (
            math.sin(ticks / 700) + 1
        ) / 2

        rec_color = (
            int(175 + 80 * pulse),
            71,
            int(120 + 46 * pulse)
        )

        pygame.draw.circle(
            self.window,
            rec_color,
            self.point(14, 13),
            int(2 * self.scale)
        )

        self.draw_text(
            "REC",
            self.small_font,
            MAGENTA,
            29, 13
        )

        self.draw_text(
            "SP",
            self.small_font,
            CYAN,
            303, 13
        )

        # VHS play icon

        pygame.draw.polygon(
            self.window,
            CYAN,
            [
                self.point(289, 10),
                self.point(289, 16),
                self.point(294, 13)
            ]
        )

        # Bottom information

        self.draw_text(
            "SCARLET JAM 3",
            self.small_font,
            MUTED_TEXT,
            37, 233
        )

        self.draw_text(
            "2026",
            self.small_font,
            MUTED_TEXT,
            303, 233
        )

    # ====================================
    # GAME LOGO
    # ====================================

    def draw_logo(self):

        frame = self.scaled_rect(
            22, 27, 276, 99
        )

        pygame.draw.rect(
            self.window,
            MIDNIGHT,
            frame,
            border_radius=int(5 * self.scale)
        )

        self.draw_neon_frame(
            frame,
            PURPLE
        )

        # Inner cyan border

        pygame.draw.rect(
            self.window,
            (35, 115, 125),
            self.scaled_rect(
                27, 32, 266, 89
            ),
            1,
            border_radius=int(3 * self.scale)
        )

        # Main title

        self.draw_neon_text(
            "A ÚLTIMA",
            self.title_font,
            MAGENTA,
            160, 59
        )

        self.draw_neon_text(
            "LOCADORA",
            self.logo_font,
            CYAN,
            160, 87
        )

        # Neon underline

        pygame.draw.line(
            self.window,
            MAGENTA,
            self.point(72, 106),
            self.point(248, 106),
            max(1, int(self.scale))
        )

    # ====================================
    # MAIN MENU OPTIONS
    # ====================================

    def draw_options(self):

        for i, option in enumerate(
            self.options
        ):

            rect = self.buttons[i]

            if i == self.selected:

                pygame.draw.rect(
                    self.window,
                    DEEP_VIOLET,
                    rect,
                    border_radius=int(2 * self.scale)
                )

                self.draw_neon_frame(
                    rect,
                    MAGENTA
                )

                # Selection arrow

                cy = 147.5 + i * 20

                pygame.draw.polygon(
                    self.window,
                    MAGENTA,
                    [
                        self.point(101, cy - 4),
                        self.point(101, cy + 4),
                        self.point(107, cy)
                    ]
                )

                color = WHITE

            else:

                color = MUTED_TEXT

            self.draw_text(
                option,
                self.menu_font,
                color,
                160,
                147.5 + i * 20
            )

    # ====================================
    # INFORMATION PANEL
    # ====================================

    def draw_panel(self, title):

        panel = self.scaled_rect(
            25, 29, 270, 185
        )

        pygame.draw.rect(
            self.window,
            MIDNIGHT,
            panel,
            border_radius=int(4 * self.scale)
        )

        self.draw_neon_frame(
            panel,
            PURPLE
        )

        self.draw_neon_text(
            title,
            self.title_font,
            CYAN,
            160, 49
        )

        pygame.draw.line(
            self.window,
            MAGENTA,
            self.point(43, 65),
            self.point(277, 65),
            max(1, int(self.scale))
        )

    # ====================================
    # CONTROLS SCREEN
    # ====================================

    def draw_controls(self):

        self.draw_panel("CONTROLES")

        controls = [
            ("WASD / SETAS", "Movimentar Lia"),
            ("E", "Interagir / continuar"),
            ("ENTER", "Confirmar resposta"),
            ("ESC", "Voltar das telas do menu")
        ]

        for i, (key, description) in enumerate(
            controls
        ):

            y = 82 + i * 28

            self.draw_text(
                key,
                self.menu_font,
                MAGENTA,
                160, y
            )

            self.draw_text(
                description,
                self.body_font,
                WHITE,
                160, y + 12
            )

        self.draw_text(
            "[ESC / E] Voltar",
            self.small_font,
            CYAN,
            160, 202
        )

    # ====================================
    # DEFINITIVE CREDITS SCREEN
    # ====================================

    def draw_credits(self):

        self.draw_panel("CRÉDITOS")

        # GAME TITLE

        self.draw_text(
            "A ÚLTIMA LOCADORA",
            self.menu_font,
            MAGENTA,
            160, 78
        )

        # PROJECT TEAM

        self.draw_text(
            "EQUIPE DO PROJETO",
            self.credit_role_font,
            MAGENTA,
            160, 97
        )

        self.draw_text(
            "Carolini Brito",
            self.credit_name_font,
            WHITE,
            160, 110
        )

        self.draw_text(
            "Jaqueline Andrade Rosa",
            self.credit_name_font,
            WHITE,
            160, 123
        )

        # AI ASSISTANCE

        self.draw_text(
            "ASSISTÊNCIA DE IA",
            self.credit_role_font,
            CYAN,
            160, 143
        )

        self.draw_text(
            "ChatGPT - OpenAI",
            self.credit_name_font,
            WHITE,
            160, 155
        )

        self.draw_text(
            "Programação, gráficos e síntese sonora",
            self.credit_detail_font,
            MUTED_TEXT,
            160, 166
        )

        # DIVIDER

        pygame.draw.line(
            self.window,
            DARK_PURPLE,
            self.point(55, 177),
            self.point(265, 177),
            max(1, int(self.scale))
        )

        # TECHNOLOGIES

        self.draw_text(
            "Python | Pygame | Google Flow Music",
            self.credit_detail_font,
            WHITE,
            160, 184
        )

        self.draw_text(
            "Scarlet Jam 3 x GTI - Retro 16-bit",
            self.credit_detail_font,
            MUTED_TEXT,
            160, 192
        )

        # RETURN TO MENU

        self.draw_text(
            "[ESC / E] Voltar",
            self.small_font,
            CYAN,
            160, 204
        )

    # ====================================
    # OPTION ACTIVATION
    # ====================================

    def activate_option(self):

        if self.selected == 0:

            return "start"

        elif self.selected == 1:

            self.screen = "controls"

        elif self.selected == 2:

            self.screen = "credits"

        elif self.selected == 3:

            return "quit"

        return None

    # ====================================
    # MENU RENDERING
    # ====================================

    def draw(self):

        self.window.blit(
            self.background,
            (0, 0)
        )

        if self.screen == "main":

            self.draw_logo()
            self.draw_options()

        elif self.screen == "controls":

            self.draw_controls()

        elif self.screen == "credits":

            self.draw_credits()

        # CRT effect

        self.window.blit(
            self.scanlines,
            (0, 0)
        )

        # VHS indicators

        self.draw_vhs_interface()

        pygame.display.flip()

    # ====================================
    # MENU LOOP
    # ====================================

    def run(self):

        while True:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    return False

                # KEYBOARD INPUT

                if event.type == pygame.KEYDOWN:

                    if self.screen != "main":

                        if event.key in (
                            pygame.K_ESCAPE,
                            pygame.K_e,
                            pygame.K_RETURN
                        ):

                            self.screen = "main"

                        continue

                    # Navigate upwards

                    if event.key in (
                        pygame.K_UP,
                        pygame.K_w
                    ):

                        self.selected = (
                            self.selected - 1
                        ) % len(self.options)

                    # Navigate downwards

                    elif event.key in (
                        pygame.K_DOWN,
                        pygame.K_s
                    ):

                        self.selected = (
                            self.selected + 1
                        ) % len(self.options)

                    # Confirm selection

                    elif event.key in (
                        pygame.K_RETURN,
                        pygame.K_e
                    ):

                        result = self.activate_option()

                        if result == "start":
                            return True

                        elif result == "quit":
                            return False

                    elif event.key == pygame.K_ESCAPE:

                        return False

                # MOUSE NAVIGATION

                elif event.type == pygame.MOUSEMOTION:

                    if self.screen == "main":

                        for i, rect in enumerate(
                            self.buttons
                        ):

                            if rect.collidepoint(
                                event.pos
                            ):

                                self.selected = i

                # MOUSE CLICK

                elif event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button != 1:

                        continue

                    if self.screen == "main":

                        for i, rect in enumerate(
                            self.buttons
                        ):

                            if rect.collidepoint(
                                event.pos
                            ):

                                self.selected = i

                                result = (
                                    self.activate_option()
                                )

                                if result == "start":
                                    return True

                                elif result == "quit":
                                    return False

                                break

                    else:

                        back_area = self.scaled_rect(
                            95, 197, 130, 14
                        )

                        if back_area.collidepoint(
                            event.pos
                        ):

                            self.screen = "main"

            self.draw()

            self.clock.tick(cfg.FPS)