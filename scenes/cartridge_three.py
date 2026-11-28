
import math
import pygame
import settings as cfg

from game.player import Player
from game.puzzle import SequencePuzzle
from graphics.surveillance import SurveillanceEffects


# ORWELLIAN PALETTE

BLACK = (17, 22, 20)
DARK = (48, 58, 53)
CONCRETE = (80, 90, 77)
STEEL = (129, 136, 123)
PALE = (173, 179, 166)
RED = (140, 56, 56)


class ObserverScene:

    def __init__(self):

        self.player = Player(154, 190)

        self.puzzle = SequencePuzzle([
            "REC",
            "PAUSE",
            "PLAY"
        ])

        self.blackout_until = 0
        self.retry_started_at = None

        self.effects = SurveillanceEffects(
            cfg.WIDTH,
            cfg.HEIGHT
        )

        self.monitors = {
            "PLAY": pygame.Rect(18, 95, 84, 78),
            "PAUSE": pygame.Rect(119, 95, 84, 78),
            "REC": pygame.Rect(220, 95, 84, 78)
        }

        self.obstacles = [
            pygame.Rect(0, 0, cfg.WIDTH, 80),
            *self.monitors.values()
        ]

        self.descriptions = {
            "PLAY": [
                "Um olho...",
                "Ele acompanha cada movimento meu.",
                "Está me observando."
            ],
            "PAUSE": [
                "Não há imagem.",
                "Apenas interferência.",
                "Como se algo estivesse escondido."
            ],
            "REC": [
                "Espera...",
                "Essa sou eu?",
                "Ele reproduz todos os meus movimentos."
            ]
        }

        self.light_overlay = self.create_lighting()

        self.label_font = pygame.font.SysFont(
            "consolas",
            8 * cfg.SCALE,
            bold=True
        )

        self.sign_font = pygame.font.SysFont(
            "consolas",
            7 * cfg.SCALE,
            bold=True
        )

    # CONCRETE ROOM

    def draw_room(self, surface):

        surface.fill(DARK)

        # Industrial floor

        for y in range(80, cfg.HEIGHT, 32):

            for x in range(0, cfg.WIDTH, 32):

                color = DARK

                if (x // 32 + y // 32) % 2:

                    color = (53, 63, 56)

                pygame.draw.rect(
                    surface,
                    color,
                    (x, y, 32, 32)
                )

                pygame.draw.rect(
                    surface,
                    BLACK,
                    (x, y, 32, 32),
                    1
                )

        # Concrete wall

        pygame.draw.rect(
            surface,
            CONCRETE,
            (0, 0, cfg.WIDTH, 80)
        )

        # Concrete panels

        for y in range(0, 80, 28):

            for x in range(0, cfg.WIDTH, 40):

                pygame.draw.rect(
                    surface,
                    DARK,
                    (x, y, 40, 28),
                    1
                )

                pygame.draw.circle(
                    surface,
                    DARK,
                    (x + 4, y + 4),
                    1
                )

                if y + 24 < 80:

                    pygame.draw.circle(
                        surface,
                        DARK,
                        (x + 36, y + 24),
                        1
                    )

        # Baseboard

        pygame.draw.rect(
            surface,
            BLACK,
            (0, 80, cfg.WIDTH, 4)
        )

        # Structural pillars

        for x in (0, 304):

            pygame.draw.rect(
                surface,
                BLACK,
                (x, 0, 16, cfg.HEIGHT)
            )

            pygame.draw.line(
                surface,
                CONCRETE,
                (x + 14, 0),
                (x + 14, cfg.HEIGHT)
            )

    # INDUSTRIAL PIPES

    def draw_pipes(self, surface):

        for y in (30, 36):

            pygame.draw.line(
                surface,
                BLACK,
                (16, y),
                (304, y),
                4
            )

            pygame.draw.line(
                surface,
                STEEL,
                (16, y - 1),
                (304, y - 1)
            )

        # Pipe brackets

        for x in range(24, 304, 40):

            pygame.draw.rect(
                surface,
                DARK,
                (x, 26, 5, 14)
            )

            pygame.draw.line(
                surface,
                STEEL,
                (x + 1, 26),
                (x + 1, 39)
            )

    # MONITOR CABLES

    def draw_cables(self, surface):

        for rect in self.monitors.values():

            x = rect.centerx

            pygame.draw.line(
                surface,
                BLACK,
                (x, 39),
                (x, rect.y),
                5
            )

            pygame.draw.line(
                surface,
                CONCRETE,
                (x - 1, 39),
                (x - 1, rect.y)
            )

            pygame.draw.rect(
                surface,
                BLACK,
                (x - 5, rect.y - 5, 10, 7)
            )

    # PROPAGANDA SIGN

    def draw_sign(self, surface):

        pygame.draw.rect(
            surface,
            BLACK,
            (92, 42, 136, 29)
        )

        pygame.draw.rect(
            surface,
            DARK,
            (94, 44, 132, 25)
        )

        pygame.draw.rect(
            surface,
            STEEL,
            (94, 44, 132, 25),
            1
        )

    # FLUORESCENT LIGHTING

    def create_lighting(self):

        overlay = pygame.Surface(
            (cfg.WIDTH, cfg.HEIGHT),
            pygame.SRCALPHA
        )

        for y in range(cfg.HEIGHT):

            for x in range(cfg.WIDTH):

                dx = (x - 160) / 150
                dy = (y - 105) / 115

                distance = math.hypot(dx, dy)

                if distance < 1:

                    opacity = int(
                        40 * (1 - distance) ** 2
                    )

                    overlay.set_at(
                        (x, y),
                        (*PALE, opacity)
                    )

        return overlay

    def draw_lighting(self, surface):

        for x in (60, 161, 262):

            pygame.draw.rect(
                surface,
                BLACK,
                (x - 28, 17, 56, 7)
            )

            color = PALE

            if self.puzzle.errors > 0:

                color = STEEL

            pygame.draw.rect(
                surface,
                color,
                (x - 25, 19, 50, 3)
            )

        if self.puzzle.errors == 0:

            surface.blit(
                self.light_overlay,
                (0, 0)
            )

    # SURVEILLANCE CAMERAS

    def draw_camera(self, surface, x, y):

        # Wall support

        pygame.draw.rect(
            surface,
            DARK,
            (x - 4, y - 7, 8, 14)
        )

        # Direction toward Lia

        direction = pygame.Vector2(
            self.player.rect.centerx - x,
            self.player.rect.centery - y
        )

        angle = 0

        if direction.length_squared() > 0:

            angle = math.degrees(
                math.atan2(
                    direction.y,
                    direction.x
                )
            )

        # Camera body

        camera = pygame.Surface(
            (20, 10),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            camera,
            BLACK,
            (1, 1, 18, 8)
        )

        pygame.draw.rect(
            camera,
            STEEL,
            (2, 2, 15, 6)
        )

        # Lens

        pygame.draw.rect(
            camera,
            DARK,
            (15, 2, 4, 6)
        )

        # Recording indicator

        pygame.draw.circle(
            camera,
            RED,
            (5, 5),
            1
        )

        rotated = pygame.transform.rotate(
            camera,
            -angle
        )

        surface.blit(
            rotated,
            rotated.get_rect(
                center=(x, y)
            )
        )

    # EYE MONITOR

    def draw_eye(self, surface, rect):

        pygame.draw.rect(
            surface,
            BLACK,
            rect
        )

        cx, cy = rect.center

        # Sclera

        pygame.draw.ellipse(
            surface,
            PALE,
            (
                cx - 26,
                cy - 13,
                52,
                26
            )
        )

        # Look toward Lia

        direction = pygame.Vector2(
            self.player.rect.centerx - cx,
            self.player.rect.centery - cy
        )

        if direction.length_squared() > 0:

            direction = direction.normalize()

        eye_x = cx + int(direction.x * 10)
        eye_y = cy + int(direction.y * 4)

        # Iris

        pygame.draw.circle(
            surface,
            CONCRETE,
            (eye_x, eye_y),
            10
        )

        # Pupil

        pygame.draw.circle(
            surface,
            BLACK,
            (eye_x, eye_y),
            5
        )

        # Reflection

        pygame.draw.circle(
            surface,
            PALE,
            (eye_x - 3, eye_y - 3),
            2
        )

    # LIVE CAMERA FEED

    def draw_live_feed(self, surface, rect):

        feed = pygame.Surface(
            rect.size
        )

        feed.fill(DARK)

        # Miniature floor

        for x in range(0, rect.width, 12):

            pygame.draw.line(
                feed,
                CONCRETE,
                (x, 0),
                (x, rect.height)
            )

        for y in range(0, rect.height, 10):

            pygame.draw.line(
                feed,
                CONCRETE,
                (0, y),
                (rect.width, y)
            )

        # Transform room coordinates into
        # monitor coordinates

        scale_x = rect.width / cfg.WIDTH
        scale_y = rect.height / cfg.HEIGHT

        # Miniature televisions

        for monitor in self.monitors.values():

            mini_rect = pygame.Rect(
                int(monitor.x * scale_x),
                int(monitor.y * scale_y),
                max(1, int(monitor.width * scale_x)),
                max(1, int(monitor.height * scale_y))
            )

            pygame.draw.rect(
                feed,
                STEEL,
                mini_rect
            )

            pygame.draw.rect(
                feed,
                BLACK,
                mini_rect,
                1
            )

        # Official Lia sprite

        mini_player = pygame.Surface(
            (
                cfg.PLAYER_WIDTH,
                cfg.PLAYER_HEIGHT
            ),
            pygame.SRCALPHA
        )

        self.player.draw(mini_player)

        mini_player = pygame.transform.grayscale(
            mini_player
        )

        mini_player = pygame.transform.scale(
            mini_player,
            (6, 9)
        )

        player_x = int(
            self.player.rect.centerx * scale_x
        )

        player_y = int(
            self.player.rect.bottom * scale_y
        )

        feed.blit(
            mini_player,
            mini_player.get_rect(
                midbottom=(
                    player_x,
                    player_y
                )
            )
        )

        # Recording indicator

        pygame.draw.circle(
            feed,
            RED,
            (5, 5),
            2
        )

        # Camera frame markers

        for x, y, dx, dy in (
            (2, 2, 1, 1),
            (rect.width - 3, 2, -1, 1),
            (2, rect.height - 3, 1, -1),
            (
                rect.width - 3,
                rect.height - 3,
                -1,
                -1
            )
        ):

            pygame.draw.lines(
                feed,
                PALE,
                False,
                [
                    (x, y + dy * 5),
                    (x, y),
                    (x + dx * 5, y)
                ]
            )

        surface.blit(
            feed,
            rect.topleft
        )

    # ERROR PHASE

    def forced_eye_active(self):

        if self.retry_started_at is None:

            return False

        elapsed = (
            pygame.time.get_ticks()
            - self.retry_started_at
        )

        # 3 seconds of eyes
        # 2 seconds of original images

        return elapsed % 5000 < 3000

    # TELEVISION BODY

    def draw_monitor(self, surface, mode, rect):

        x = rect.x
        y = rect.y

        # Shadow

        pygame.draw.rect(
            surface,
            BLACK,
            rect.move(3, 4)
        )

        # Metal casing

        pygame.draw.rect(
            surface,
            DARK,
            rect
        )

        pygame.draw.rect(
            surface,
            BLACK,
            rect,
            2
        )

        pygame.draw.rect(
            surface,
            CONCRETE,
            (x + 3, y + 3, 78, 63)
        )

        # Screen

        screen = pygame.Rect(
            x + 8,
            y + 8,
            68,
            48
        )

        pygame.draw.rect(
            surface,
            BLACK,
            screen.inflate(4, 4),
            border_radius=4
        )

        disabled = (
            mode in self.puzzle.player_sequence
        )

        if disabled:

            # Permanently disabled screen

            pygame.draw.rect(
                surface,
                BLACK,
                screen
            )

        else:

            # Eyes after first mistake

            if self.forced_eye_active():

                self.draw_eye(
                    surface,
                    screen
                )

            elif mode == "PLAY":

                self.draw_eye(
                    surface,
                    screen
                )

            elif mode == "PAUSE":

                self.effects.draw_static(
                    surface,
                    screen
                )

            elif mode == "REC":

                self.draw_live_feed(
                    surface,
                    screen
                )

            # CRT effects

            self.effects.apply_screen(
                surface,
                screen,
                damaged=self.puzzle.errors > 0
            )

        # Channel label background

        pygame.draw.rect(
            surface,
            BLACK,
            (x + 8, y + 60, 68, 13)
        )

        # Power indicator

        led_color = RED

        if disabled:

            led_color = DARK

        pygame.draw.circle(
            surface,
            led_color,
            (x + 14, y + 66),
            2
        )

        # Interaction highlight

        if self.get_nearby_object() == mode:

            pygame.draw.rect(
                surface,
                STEEL,
                rect,
                1
            )

    # ENVIRONMENTAL DAMAGE

    def draw_damage(self, surface):

        if self.puzzle.errors == 0:

            return

        self.effects.apply_room_damage(
            surface
        )

        # Cracked concrete

        for x in (40, 80, 240, 280):

            pygame.draw.lines(
                surface,
                BLACK,
                False,
                [
                    (x, 40),
                    (x + 4, 48),
                    (x - 2, 59),
                    (x + 5, 72)
                ],
                2
            )

        # Red surveillance lights

        for x in (60, 161, 262):

            pygame.draw.rect(
                surface,
                RED,
                (x - 3, 10, 6, 4)
            )

    # COMPLETE SCENE

    def draw(self, surface):

        if pygame.time.get_ticks() < self.blackout_until:

            surface.fill(BLACK)

            return

        self.draw_room(surface)

        self.draw_pipes(surface)

        self.draw_cables(surface)

        self.draw_lighting(surface)

        self.draw_sign(surface)

        self.draw_camera(
            surface, 24, 51
        )

        self.draw_camera(
            surface, 296, 51
        )

        self.draw_damage(surface)

        for mode, rect in self.monitors.items():

            self.draw_monitor(
                surface,
                mode,
                rect
            )

        # Lia loses her original colors

        self.effects.draw_player(
            surface,
            self.player
        )

    # INTERACTION SYSTEM

    def get_nearby_object(self):

        area = self.player.rect.inflate(
            20, 20
        )

        nearby = [
            mode
            for mode, rect in self.monitors.items()
            if area.colliderect(rect)
        ]

        if not nearby:

            return None

        px, py = self.player.rect.center

        return min(
            nearby,
            key=lambda mode: (
                self.monitors[mode].centerx - px
            ) ** 2 + (
                self.monitors[mode].centery - py
            ) ** 2
        )

    # PLAYER UPDATE

    def update(self):

        self.player.move(
            self.obstacles
        )

    # PUZZLE INTERACTIONS

    def handle_key(self, key, dialogue):

        if self.puzzle.solved or self.puzzle.failed:

            return

        nearby = self.get_nearby_object()

        if nearby is None:

            return

        # Examine monitor

        if key == pygame.K_e:

            if nearby in self.puzzle.player_sequence:

                dialogue.start([
                    "Este monitor já está desligado."
                ])

                return

            dialogue.start(
                self.descriptions[nearby]
            )

        # Disable monitor

        elif key == pygame.K_RETURN:

            if nearby in self.puzzle.player_sequence:

                return

            result = self.puzzle.submit(
                nearby
            )

            # Correct intermediate step

            if result == "progress":

                dialogue.start([
                    "O monitor desligou.",
                    "Preciso continuar."
                ])

            # Complete sequence

            elif result == "correct":

                dialogue.start([
                    "O último monitor desligou.",
                    "Finalmente...",
                    "Ninguém está me observando."
                ])

            # First mistake

            elif result == "retry":

                self.retry_started_at = (
                    pygame.time.get_ticks()
                )

                self.player.rect.topleft = (
                    154, 190
                )

                dialogue.start([
                    "SEQUÊNCIA NÃO AUTORIZADA.",
                    "COMPORTAMENTO INADEQUADO DETECTADO.",
                    "O SISTEMA CONTINUA OBSERVANDO.",
                    "ÚLTIMA OPORTUNIDADE."
                ], speaker="Sistema")

            # Second mistake

            elif result == "failed":

                dialogue.start([
                    "REINCIDÊNCIA DETECTADA.",
                    "INDIVIDUALIDADE NÃO AUTORIZADA.",
                    "PERMANÊNCIA DEFINITIVA."
                ], speaker="Sistema")

    # HIGH-RESOLUTION INTERFACE

    def draw_ui(self, surface, font, dialogue):

        if pygame.time.get_ticks() < self.blackout_until:

            return

        width, height = surface.get_size()

        sx = width / cfg.WIDTH
        sy = height / cfg.HEIGHT

        # Propaganda text

        slogans = [
            ("O SISTEMA OBSERVA.", PALE, 52),
            ("OBEDECER É EXISTIR.", RED, 63)
        ]

        for message, color, y in slogans:

            text = self.sign_font.render(
                message,
                True,
                color
            )

            surface.blit(
                text,
                text.get_rect(
                    center=(
                        int(160 * sx),
                        int(y * sy)
                    )
                )
            )

        # Monitor labels

        for mode, rect in self.monitors.items():

            color = PALE

            if mode in self.puzzle.player_sequence:

                color = CONCRETE

            label = self.label_font.render(
                mode,
                True,
                color
            )

            surface.blit(
                label,
                label.get_rect(
                    center=(
                        int(rect.centerx * sx),
                        int((rect.y + 66) * sy)
                    )
                )
            )

        # Top HUD

        pygame.draw.rect(
            surface,
            BLACK,
            (0, 0, width, 44)
        )

        pygame.draw.line(
            surface,
            STEEL,
            (0, 43),
            (width, 43)
        )

        title = font.render(
            "CARTUCHO 03",
            True,
            PALE
        )

        attempts_color = PALE

        if self.puzzle.errors > 0:

            attempts_color = (191, 108, 108)

        attempts = font.render(
            f"Chances: {self.puzzle.attempts}/2",
            True,
            attempts_color
        )

        surface.blit(title, (16, 10))

        surface.blit(
            attempts,
            (
                width - attempts.get_width() - 16,
                10
            )
        )

        if dialogue.active:

            return

        # Bottom HUD

        pygame.draw.rect(
            surface,
            BLACK,
            (0, height - 70, width, 70)
        )

        pygame.draw.line(
            surface,
            STEEL,
            (0, height - 70),
            (width, height - 70)
        )

        completed = len(
            self.puzzle.player_sequence
        )

        progress = font.render(
            f"Canais desativados: {completed}/3",
            True,
            PALE
        )

        surface.blit(
            progress,
            (16, height - 62)
        )

        # Interaction instructions

        nearby = self.get_nearby_object()

        hint = "WASD / Setas - Explorar"

        if nearby in self.puzzle.player_sequence:

            hint = "Canal desativado"

        elif nearby in self.monitors:

            hint = "[E] Examinar | [ENTER] Desativar"

        text = font.render(
            hint,
            True,
            STEEL
        )

        surface.blit(
            text,
            (16, height - 32)
        )
