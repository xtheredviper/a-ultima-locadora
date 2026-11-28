
import math
import pygame
import settings as cfg

from game.player import Player
from game.puzzle import Puzzle
from graphics.vhs import VHSEffects


# FADED VHS PALETTE

CHARCOAL = (40, 47, 48)
DARK_GREEN = (83, 100, 95)
FADED_TEAL = (119, 147, 141)
DUSTY_PINK = (174, 151, 158)
AGED_PLASTIC = (190, 169, 123)
OFF_WHITE = (209, 203, 187)

WALL_COLOR = (173, 181, 165)
FLOOR_LIGHT = (137, 149, 140)
FLOOR_DARK = (121, 135, 126)

WARNING = (166, 111, 108)


class PhoneScene:

    def __init__(self, correct_time):

        self.player = Player(154, 170)

        self.puzzle = Puzzle(correct_time)

        self.blackout_until = 0

        self.vhs = VHSEffects(
            cfg.WIDTH,
            cfg.HEIGHT
        )

        self.message = [
            "Você ainda acha que é a câmera...",
            "Mas é só o reflexo.",
            "Mate primeiro quem te imita.",
            "Depois, quem te esconde.",
            "E, por último, quem te assiste."
        ]

        self.phones = {
            "19:12": pygame.Rect(22, 102, 76, 48),
            "23:47": pygame.Rect(121, 102, 76, 48),
            "00:00": pygame.Rect(220, 102, 76, 48)
        }

        self.sign = pygame.Rect(
            132, 31, 56, 50
        )

        self.obstacles = [
            pygame.Rect(0, 0, cfg.WIDTH, 80),
            *self.phones.values()
        ]

        self.sign_font = pygame.font.SysFont(
            "consolas",
            max(1, int(6 * cfg.SCALE)),
            bold=True
        )

        self.light_overlay = (
            self.create_light_overlay()
        )

    # ROOM

    def draw_room(self, surface):

        surface.fill(FLOOR_LIGHT)

        # Checkered floor

        for y in range(80, cfg.HEIGHT, 16):

            for x in range(0, cfg.WIDTH, 16):

                if (x // 16 + y // 16) % 2 == 0:

                    color = FLOOR_LIGHT

                else:

                    color = FLOOR_DARK

                pygame.draw.rect(
                    surface,
                    color,
                    (x, y, 16, 16)
                )

                pygame.draw.rect(
                    surface,
                    (101, 118, 110),
                    (x, y, 16, 16),
                    1
                )

        # Main wall

        pygame.draw.rect(
            surface,
            WALL_COLOR,
            (0, 0, cfg.WIDTH, 80)
        )

        # Wall divisions

        for x in range(0, cfg.WIDTH, 64):

            pygame.draw.line(
                surface,
                (156, 166, 153),
                (x, 0),
                (x, 58)
            )

        # Lower wall

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (0, 58, cfg.WIDTH, 22)
        )

        pygame.draw.line(
            surface,
            FADED_TEAL,
            (0, 58),
            (cfg.WIDTH, 58),
            2
        )

        # Ceiling shadow

        pygame.draw.rect(
            surface,
            CHARCOAL,
            (0, 0, cfg.WIDTH, 7)
        )

        # Side walls

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (0, 0, 16, cfg.HEIGHT)
        )

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (304, 0, 16, cfg.HEIGHT)
        )

    # FLUORESCENT LIGHTING

    def create_light_overlay(self):

        overlay = pygame.Surface(
            (cfg.WIDTH, cfg.HEIGHT),
            pygame.SRCALPHA
        )

        for y in range(cfg.HEIGHT):

            for x in range(cfg.WIDTH):

                dx = (x - 160) / 115
                dy = (y - 55) / 100

                distance = math.hypot(dx, dy)

                if distance < 1:

                    opacity = int(
                        48 * (1 - distance) ** 2
                    )

                    overlay.set_at(
                        (x, y),
                        (*OFF_WHITE, opacity)
                    )

        return overlay

    def draw_fluorescent_light(self, surface):

        # Fixture shadow

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (108, 19, 104, 7)
        )

        # Light fixture

        pygame.draw.rect(
            surface,
            CHARCOAL,
            (106, 16, 108, 6)
        )

        # Fluorescent tube

        tube_color = OFF_WHITE

        if self.puzzle.errors > 0:

            tube_color = (154, 155, 137)

        pygame.draw.rect(
            surface,
            tube_color,
            (110, 17, 100, 3)
        )

        # Ambient light

        if self.puzzle.errors == 0:

            surface.blit(
                self.light_overlay,
                (0, 0)
            )

    # FILING CABINETS

    def draw_cabinet(self, surface, x, y):

        # Shadow

        pygame.draw.rect(
            surface,
            CHARCOAL,
            (x + 3, y + 3, 46, 54)
        )

        # Cabinet body

        pygame.draw.rect(
            surface,
            FADED_TEAL,
            (x, y, 46, 54)
        )

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (x, y, 46, 54),
            1
        )

        # Drawers

        for i in range(3):

            drawer_y = y + 3 + i * 16

            pygame.draw.rect(
                surface,
                (151, 168, 160),
                (x + 3, drawer_y, 40, 14)
            )

            pygame.draw.rect(
                surface,
                DARK_GREEN,
                (x + 3, drawer_y, 40, 14),
                1
            )

            # Drawer label

            pygame.draw.rect(
                surface,
                OFF_WHITE,
                (x + 5, drawer_y + 3, 8, 4)
            )

            # Handle

            pygame.draw.rect(
                surface,
                DARK_GREEN,
                (x + 17, drawer_y + 5, 12, 3)
            )

            pygame.draw.line(
                surface,
                FADED_TEAL,
                (x + 17, drawer_y + 5),
                (x + 28, drawer_y + 5)
            )

    def draw_cabinets(self, surface):

        for x in (20, 76, 198, 254):

            self.draw_cabinet(
                surface,
                x,
                26
            )

    # DEPARTMENT SIGN

    def draw_sign(self, surface):

        pygame.draw.rect(
            surface,
            CHARCOAL,
            (134, 33, 56, 33)
        )

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (132, 31, 56, 33)
        )

        pygame.draw.rect(
            surface,
            OFF_WHITE,
            (135, 34, 50, 27)
        )

        if self.get_nearby_object() == "sign":

            pygame.draw.rect(
                surface,
                OFF_WHITE,
                (132, 31, 56, 33),
                1
            )

    # TELEPHONES

    def draw_phone(self, surface, rect, time):

        x = rect.x
        y = rect.y

        # Desk shadow

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            (x + 3, y + 4, 76, 48)
        )

        # Desk body

        pygame.draw.rect(
            surface,
            (155, 147, 145),
            rect
        )

        pygame.draw.rect(
            surface,
            DARK_GREEN,
            rect,
            1
        )

        # Faded pink tabletop

        pygame.draw.rect(
            surface,
            DUSTY_PINK,
            (x + 2, y + 2, 72, 32)
        )

        # Desk edge

        pygame.draw.rect(
            surface,
            (130, 114, 120),
            (x + 2, y + 32, 72, 3)
        )

        # Telephone shadow

        pygame.draw.rect(
            surface,
            (108, 101, 91),
            (x + 20, y + 10, 40, 23),
            border_radius=3
        )

        # Aged plastic phone body

        pygame.draw.rect(
            surface,
            AGED_PLASTIC,
            (x + 18, y + 8, 40, 23),
            border_radius=3
        )

        # Handset

        pygame.draw.rect(
            surface,
            OFF_WHITE,
            (x + 16, y + 5, 44, 8),
            border_radius=3
        )

        pygame.draw.line(
            surface,
            (227, 219, 196),
            (x + 20, y + 6),
            (x + 55, y + 6)
        )

        # Rotary dial

        pygame.draw.circle(
            surface,
            (130, 122, 102),
            (x + 38, y + 22),
            8
        )

        pygame.draw.circle(
            surface,
            AGED_PLASTIC,
            (x + 38, y + 22),
            3
        )

        # Rotary dial holes

        for i in range(8):

            angle = i * math.pi / 4

            hole_x = x + 38 + int(
                5 * math.sin(angle)
            )

            hole_y = y + 22 + int(
                5 * math.cos(angle)
            )

            pygame.draw.circle(
                surface,
                DARK_GREEN,
                (hole_x, hole_y),
                1
            )

        # Disconnected cable

        pygame.draw.lines(
            surface,
            CHARCOAL,
            False,
            [
                (x + 59, y + 12),
                (x + 66, y + 14),
                (x + 66, y + 22),
                (x + 61, y + 28),
                (x + 60, y + 34)
            ],
            1
        )

        # Slowly pulsing indicator

        ticks = pygame.time.get_ticks()

        pulse = (
            math.sin(ticks / 650) + 1
        ) / 2

        led_color = (
            int(120 + 46 * pulse),
            int(78 + 33 * pulse),
            int(76 + 32 * pulse)
        )

        pygame.draw.circle(
            surface,
            led_color,
            (x + 55, y + 28),
            2
        )

        # Label background

        pygame.draw.rect(
            surface,
            OFF_WHITE,
            (x + 14, y + 35, 48, 12)
        )

        # Interaction highlight

        if self.get_nearby_object() == time:

            pygame.draw.rect(
                surface,
                OFF_WHITE,
                rect,
                1
            )

    def draw_phones(self, surface):

        for time, rect in self.phones.items():

            self.draw_phone(
                surface,
                rect,
                time
            )

    # ENVIRONMENTAL DAMAGE

    def draw_damage(self, surface):

        if self.puzzle.errors == 0:
            return

        for x in (25, 88, 208, 270):

            pygame.draw.lines(
                surface,
                DARK_GREEN,
                False,
                [
                    (x, 8),
                    (x + 2, 24),
                    (x - 1, 38),
                    (x + 3, 50)
                ],
                2
            )

        # Water stains

        for rect in (
            (18, 65, 25, 12),
            (115, 70, 18, 8),
            (240, 65, 34, 10)
        ):

            pygame.draw.ellipse(
                surface,
                (89, 110, 100),
                rect
            )

    # COMPLETE SCENE

    def draw(self, surface):

        self.draw_room(surface)

        self.draw_fluorescent_light(surface)

        self.draw_cabinets(surface)

        self.draw_sign(surface)

        self.draw_phones(surface)

        self.draw_damage(surface)

        # Draw Lia using the official sprite

        self.player.draw(surface)

        # Apply VHS effects to the entire world

        self.vhs.apply(
            surface,
            damaged=self.puzzle.errors > 0
        )

    # INTERACTION SYSTEM

    def get_nearby_object(self):

        area = self.player.rect.inflate(
            20, 20
        )

        if area.colliderect(self.sign):

            return "sign"

        nearby = [
            time
            for time, rect in self.phones.items()
            if area.colliderect(rect)
        ]

        if not nearby:
            return None

        px, py = self.player.rect.center

        return min(
            nearby,
            key=lambda time: (
                self.phones[time].centerx - px
            ) ** 2 + (
                self.phones[time].centery - py
            ) ** 2
        )

    # PLAYER UPDATE

    def update(self):

        self.player.move(self.obstacles)

    # PUZZLE INTERACTIONS

    def handle_key(self, key, dialogue):

        if self.puzzle.solved or self.puzzle.failed:
            return

        nearby = self.get_nearby_object()

        # Examine objects

        if key == pygame.K_e:

            if nearby == "sign":

                dialogue.start([
                    "DEPARTAMENTO DE RETORNO DE CHAMADAS",
                    "Todas as solicitações de retorno deverão ser realizadas no horário de origem.",
                    "Não serão toleradas divergências."
                ], speaker="Aviso")

            elif nearby in self.phones:

                dialogue.start([
                    f"A etiqueta indica {nearby}.",
                    "O cabo está desconectado...",
                    "Então por que está tocando?"
                ])

        # Answer telephone

        elif key == pygame.K_RETURN:

            if nearby not in self.phones:
                return

            result = self.puzzle.submit(nearby)

            # Correct telephone

            if result == "correct":

                dialogue.start([
                    "Alô...?",
                    "Está me ouvindo?",
                    *self.message,
                    "Por favor."
                ], speaker="Voz desconhecida")

            # First mistake

            elif result == "retry":

                self.player.rect.topleft = (
                    154, 170
                )

                dialogue.start([
                    "Meu primeiro turno de fechamento...",
                    "Meu primeiro turno de fechamento...",
                    "Meu primeiro turno de fechamento...",
                    "SOLICITAÇÃO INDEFERIDA.",
                    "Uma tentativa restante."
                ], speaker="Telefone")

            # Second mistake

            elif result == "failed":

                dialogue.start([
                    "SOLICITAÇÃO INDEFERIDA.",
                    "Não há mais chamadas disponíveis.",
                    "Sua permanência foi autorizada."
                ], speaker="Telefone")

    # HIGH-RESOLUTION INTERFACE

    def draw_ui(self, surface, font, dialogue):

        width, height = surface.get_size()

        scale_x = width / cfg.WIDTH
        scale_y = height / cfg.HEIGHT

        # Department sign

        sign_lines = [
            "DEPARTAMENTO",
            "DE RETORNO",
            "DE CHAMADAS"
        ]

        for i, line in enumerate(sign_lines):

            text = self.sign_font.render(
                line,
                True,
                DARK_GREEN
            )

            surface.blit(
                text,
                text.get_rect(
                    center=(
                        int(160 * scale_x),
                        int((40 + i * 7) * scale_y)
                    )
                )
            )

        # Telephone labels

        for time, rect in self.phones.items():

            label = font.render(
                time,
                True,
                CHARCOAL
            )

            position = (
                int(rect.centerx * scale_x),
                int((rect.y + 41) * scale_y)
            )

            surface.blit(
                label,
                label.get_rect(center=position)
            )

        # Top HUD

        pygame.draw.rect(
            surface,
            CHARCOAL,
            (0, 0, width, 44)
        )

        pygame.draw.line(
            surface,
            FADED_TEAL,
            (0, 43),
            (width, 43),
            2
        )

        title = font.render(
            "CARTUCHO 02",
            True,
            OFF_WHITE
        )

        attempts_color = OFF_WHITE

        if self.puzzle.errors > 0:

            attempts_color = (220, 158, 150)

        lives = font.render(
            f"Chances: {self.puzzle.attempts}/2",
            True,
            attempts_color
        )

        surface.blit(title, (16, 10))

        surface.blit(
            lives,
            (width - lives.get_width() - 16, 10)
        )

        if dialogue.active:
            return

        # Interaction instructions

        nearby = self.get_nearby_object()

        hint = "WASD / Setas - Explorar"

        if nearby == "sign":

            hint = "[E] Ler aviso"

        elif nearby in self.phones:

            hint = "[E] Examinar | [ENTER] Atender"

        # Bottom HUD

        pygame.draw.rect(
            surface,
            CHARCOAL,
            (0, height - 44, width, 44)
        )

        pygame.draw.line(
            surface,
            FADED_TEAL,
            (0, height - 44),
            (width, height - 44),
            2
        )

        text = font.render(
            hint,
            True,
            OFF_WHITE
        )

        surface.blit(
            text,
            (16, height - 35)
        )
