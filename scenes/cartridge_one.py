
import math
import pygame
import settings as cfg

from game.player import Player
from game.puzzle import Puzzle
from graphics.film import FilmEffects


# CINEMATIC PALETTE

BLACK = (33, 28, 21)
DARK = (73, 60, 44)
BROWN = (128, 107, 78)
SEPIA = (176, 154, 116)
CREAM = (214, 197, 160)
IVORY = (239, 227, 201)


# OBJECT PALETTE

PORCELAIN = (250, 245, 231)
PORCELAIN_SHADOW = (164, 151, 129)
PORCELAIN_LIGHT = (255, 252, 244)

COFFEE = (48, 29, 18)

WOOD_DARK = (55, 40, 28)
WOOD_LIGHT = (105, 81, 57)

BRASS = (191, 161, 100)


# PIXEL ART PALETTE

PIXEL_COLORS = {
    "H": (30, 25, 19),
    "S": (180, 183, 178),
    "L": (245, 239, 222),
    "M": (220, 222, 213),
    "B": (191, 161, 100),
    "C": (143, 125, 100),
    "W": (105, 81, 57)
}


# CLOCK HAND SPRITE

POINTER_PIXELS = [
    "..........HH",
    ".........HMH",
    "........HMLH",
    ".......HMLH.",
    "......HMLH..",
    ".....HMLH...",
    "....HMLH....",
    "...HMLH.....",
    "..HMLH......",
    "..HSH.......",
    ".HBBBH......",
    "HB...BH.....",
    "HB...BH.....",
    ".HBBBH......"
]


# FOLDED GLOVE SPRITE

GLOVE_PIXELS = [
    "....HHHHH.....",
    "...HLLLLLHH...",
    "..HLLLLLLCLH..",
    ".HLLLLLLCLLLH.",
    ".HCCLLLLCLLLH.",
    "HLLLLHHHHLLLH.",
    "HLLLLLLLLHLLH.",
    "HCLLLLLLLLHH..",
    "HBCCCCCCCCH...",
    "HBBBBBBBBH....",
    ".HHHHHHHH....."
]


# ANTIQUE KNIFE SPRITE

KNIFE_PIXELS = [
    ".....H...",
    "....HLH..",
    "...HSLH..",
    "..HMSLH..",
    "..HMSLH..",
    "..HMSLH..",
    "..HMSLH..",
    "..HMSLH..",
    "..HMSLH..",
    ".HBBBBBH.",
    "..HWWWH..",
    "..HWBWH..",
    "..HWWWH..",
    "..HWBWH..",
    "..HWWWH..",
    "..HHHHH.."
]


# PIXEL ART RENDERER

def draw_pixel_art(surface, pixels, center):

    width = max(len(row) for row in pixels)
    height = len(pixels)

    start_x = center[0] - width // 2
    start_y = center[1] - height // 2

    for y, row in enumerate(pixels):

        for x, symbol in enumerate(row):

            if symbol == ".":
                continue

            color = PIXEL_COLORS[symbol]

            surface.set_at(
                (start_x + x, start_y + y),
                color
            )


class ClockScene:

    def __init__(self):

        self.player = Player(154, 170)

        self.puzzle = Puzzle("knife")

        self.selected_item = None
        self.blackout_until = 0

        self.film = FilmEffects(
            cfg.WIDTH,
            cfg.HEIGHT
        )

        # Interaction areas

        self.objects = {
            "clock": pygame.Rect(132, 32, 56, 105),
            "pointer": pygame.Rect(212, 104, 26, 48),
            "glove": pygame.Rect(241, 104, 26, 48),
            "knife": pygame.Rect(270, 104, 26, 48)
        }

        # Collision areas

        self.obstacles = [
            self.objects["clock"],
            pygame.Rect(24, 104, 84, 48),
            pygame.Rect(210, 104, 88, 48)
        ]

        self.item_names = {
            "pointer": "Ponteiro metálico",
            "glove": "Luva vazia",
            "knife": "Faca antiga"
        }

        self.descriptions = {
            "pointer": "Um ponteiro metálico. Está gelado.",
            "glove": "Uma luva vazia, cuidadosamente dobrada.",
            "knife": "Uma faca antiga. Por que isso estaria aqui?"
        }

    # ROOM

    def draw_room(self, surface):

        surface.fill(BROWN)

        # Wooden floor

        for y in range(80, cfg.HEIGHT, 16):

            offset = 20 if (y // 16) % 2 else 0

            for x in range(-offset, cfg.WIDTH, 40):

                pygame.draw.rect(
                    surface, DARK,
                    (x, y, 40, 16), 1
                )

                pygame.draw.line(
                    surface, SEPIA,
                    (x + 5, y + 5),
                    (x + 18, y + 5)
                )

                pygame.draw.line(
                    surface, (130, 105, 77),
                    (x + 24, y + 11),
                    (x + 35, y + 11)
                )

        # Antique wallpaper

        pygame.draw.rect(
            surface, SEPIA,
            (0, 0, cfg.WIDTH, 80)
        )

        for x in range(0, cfg.WIDTH, 16):

            pygame.draw.line(
                surface, BROWN,
                (x, 0), (x, 80)
            )

            for y in range(4, 76, 24):

                pygame.draw.polygon(
                    surface,
                    CREAM,
                    [
                        (x + 8, y),
                        (x + 11, y + 5),
                        (x + 8, y + 10),
                        (x + 5, y + 5)
                    ],
                    1
                )

        # Baseboard

        pygame.draw.rect(
            surface, DARK,
            (0, 76, cfg.WIDTH, 5)
        )

        # Room boundaries

        pygame.draw.rect(
            surface, BLACK,
            surface.get_rect(), 4
        )

    # ANTIQUE PORTRAITS

    def draw_portrait(self, surface, x, y):

        pygame.draw.rect(
            surface, DARK,
            (x, y, 29, 36)
        )

        pygame.draw.rect(
            surface, CREAM,
            (x + 3, y + 3, 23, 30), 1
        )

        pygame.draw.rect(
            surface, BLACK,
            (x + 5, y + 5, 19, 26)
        )

        # Faceless silhouette

        pygame.draw.ellipse(
            surface, SEPIA,
            (x + 10, y + 8, 9, 13)
        )

        pygame.draw.ellipse(
            surface, BROWN,
            (x + 7, y + 19, 15, 12)
        )

    # CLOCK

    def draw_clock(self, surface):

        # Shadow

        pygame.draw.rect(
            surface, BLACK,
            (135, 35, 56, 105)
        )

        # Wooden structure

        pygame.draw.rect(
            surface, DARK,
            (132, 32, 56, 105)
        )

        pygame.draw.rect(
            surface, BROWN,
            (128, 29, 64, 7)
        )

        pygame.draw.rect(
            surface, BROWN,
            (128, 133, 64, 7)
        )

        # Decorative pillars

        for x in (135, 182):

            pygame.draw.line(
                surface, BROWN,
                (x, 39), (x, 132), 2
            )

        # Clock face

        pygame.draw.circle(
            surface, BLACK,
            (160, 54), 23
        )

        pygame.draw.circle(
            surface, CREAM,
            (160, 54), 19
        )

        # Hour marks

        for i in range(12):

            angle = i * math.pi / 6

            x = 160 + int(
                15 * math.sin(angle)
            )

            y = 54 - int(
                15 * math.cos(angle)
            )

            pygame.draw.circle(
                surface, DARK,
                (x, y), 1
            )

        pygame.draw.circle(
            surface, DARK,
            (160, 54), 2
        )

        # Pendulum compartment

        pygame.draw.rect(
            surface, BLACK,
            (142, 80, 36, 48)
        )

        pygame.draw.rect(
            surface, BROWN,
            (142, 80, 36, 48), 2
        )

        self.draw_pendulum(surface)

        if self.puzzle.solved:
            self.draw_clock_hands(surface)

    # ANIMATED PENDULUM

    def draw_pendulum(self, surface):

        pivot_x = 160
        pivot_y = 84

        angle = 0

        if self.puzzle.solved:

            ticks = pygame.time.get_ticks()

            angle = math.sin(
                ticks / 420
            ) * 0.28

        length = 30

        end_x = pivot_x + int(
            length * math.sin(angle)
        )

        end_y = pivot_y + int(
            length * math.cos(angle)
        )

        pygame.draw.line(
            surface, SEPIA,
            (pivot_x, pivot_y),
            (end_x, end_y), 2
        )

        pygame.draw.circle(
            surface, BROWN,
            (end_x, end_y), 8
        )

        pygame.draw.circle(
            surface, CREAM,
            (end_x, end_y), 8, 1
        )

    # TIME: 23:47

    def draw_clock_hands(self, surface):

        hour_angle = math.pi * 2 * (
            (11 + 47 / 60) / 12
        )

        minute_angle = math.pi * 2 * (
            47 / 60
        )

        hour_x = 160 + int(
            11 * math.sin(hour_angle)
        )

        hour_y = 54 - int(
            11 * math.cos(hour_angle)
        )

        minute_x = 160 + int(
            17 * math.sin(minute_angle)
        )

        minute_y = 54 - int(
            17 * math.cos(minute_angle)
        )

        pygame.draw.line(
            surface, DARK,
            (160, 54),
            (hour_x, hour_y), 2
        )

        pygame.draw.line(
            surface, BROWN,
            (160, 54),
            (minute_x, minute_y), 3
        )

    # ANIMATED STEAM

    def draw_steam(self, surface, x, y):

        ticks = pygame.time.get_ticks()

        steam = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        for i in range(3):

            progress = (
                ticks / 1400 + i / 3
            ) % 1

            steam_x = x + int(
                math.sin(progress * 6 + i) * 3
            )

            steam_y = y - int(
                progress * 16
            )

            opacity = int(
                115 * (1 - progress)
            )

            pygame.draw.line(
                steam,
                (*PORCELAIN_LIGHT, opacity),
                (steam_x, steam_y),
                (steam_x + 1, steam_y - 4),
                1
            )

        surface.blit(steam, (0, 0))

    # DETAILED COFFEE CUP

    def draw_coffee_cup(
        self, surface, x, y, pattern=False
    ):

        # Saucer shadow

        pygame.draw.ellipse(
            surface, WOOD_DARK,
            (x - 13, y + 12, 28, 9)
        )

        # Porcelain saucer

        pygame.draw.ellipse(
            surface, DARK,
            (x - 13, y + 10, 26, 9)
        )

        pygame.draw.ellipse(
            surface, PORCELAIN,
            (x - 12, y + 10, 24, 8)
        )

        # Decorative saucer ring

        pygame.draw.ellipse(
            surface, PORCELAIN_SHADOW,
            (x - 9, y + 11, 18, 5), 1
        )

        # Cup handle

        pygame.draw.ellipse(
            surface, BLACK,
            (x + 5, y + 2, 9, 10), 3
        )

        pygame.draw.ellipse(
            surface, PORCELAIN,
            (x + 6, y + 3, 7, 8), 2
        )

        # Cup body

        pygame.draw.polygon(
            surface,
            BLACK,
            [
                (x - 9, y),
                (x + 9, y),
                (x + 7, y + 10),
                (x + 4, y + 13),
                (x - 4, y + 13),
                (x - 7, y + 10)
            ]
        )

        pygame.draw.polygon(
            surface,
            PORCELAIN,
            [
                (x - 8, y + 1),
                (x + 8, y + 1),
                (x + 6, y + 10),
                (x + 3, y + 12),
                (x - 3, y + 12),
                (x - 6, y + 10)
            ]
        )

        # Ceramic shading

        pygame.draw.line(
            surface, PORCELAIN_SHADOW,
            (x + 6, y + 4),
            (x + 4, y + 10), 2
        )

        pygame.draw.line(
            surface, PORCELAIN_LIGHT,
            (x - 6, y + 4),
            (x - 5, y + 9), 2
        )

        # Upper rim

        pygame.draw.ellipse(
            surface, BLACK,
            (x - 9, y - 3, 18, 7)
        )

        pygame.draw.ellipse(
            surface, PORCELAIN_LIGHT,
            (x - 8, y - 3, 16, 6)
        )

        # Dark coffee

        coffee_color = COFFEE

        if self.puzzle.errors > 0:
            coffee_color = (23, 17, 13)

        pygame.draw.ellipse(
            surface, coffee_color,
            (x - 6, y - 2, 12, 4)
        )

        # Coffee reflection

        pygame.draw.line(
            surface, (148, 114, 80),
            (x - 4, y - 1),
            (x, y - 1)
        )

        # Decorative porcelain band

        if pattern:

            pygame.draw.line(
                surface, BROWN,
                (x - 5, y + 8),
                (x + 4, y + 8)
            )

            pygame.draw.rect(
                surface, BRASS,
                (x - 1, y + 6, 2, 3)
            )

        self.draw_steam(
            surface, x, y - 5
        )

    # COFFEE TABLE

    def draw_tea_table(self, surface):

        # Floor shadow

        pygame.draw.ellipse(
            surface, DARK,
            (24, 140, 84, 18)
        )

        # Table legs

        for x in (32, 90):

            pygame.draw.rect(
                surface, WOOD_DARK,
                (x, 126, 6, 26)
            )

            pygame.draw.line(
                surface, WOOD_LIGHT,
                (x + 1, 128),
                (x + 1, 149)
            )

        # Tabletop thickness

        pygame.draw.ellipse(
            surface, BLACK,
            (24, 104, 84, 38)
        )

        pygame.draw.ellipse(
            surface, WOOD_LIGHT,
            (25, 104, 82, 32)
        )

        # Decorative wooden edge

        pygame.draw.ellipse(
            surface, BROWN,
            (27, 106, 78, 28), 1
        )

        pygame.draw.ellipse(
            surface, DARK,
            (30, 108, 72, 24)
        )

        # Wooden grain

        for x, y, length in (
            (32, 115, 10),
            (53, 109, 13),
            (65, 130, 14),
            (88, 114, 10)
        ):

            pygame.draw.line(
                surface, WOOD_LIGHT,
                (x, y),
                (x + length, y)
            )

        # Porcelain cups

        self.draw_coffee_cup(
            surface, 44, 113,
            pattern=False
        )

        self.draw_coffee_cup(
            surface, 82, 113,
            pattern=True
        )

    # OBJECT DISPLAY PADS

    def draw_object_pad(self, surface, x):

        pygame.draw.rect(
            surface, BLACK,
            (x, 108, 24, 27)
        )

        pygame.draw.rect(
            surface, (61, 51, 40),
            (x + 1, 109, 22, 25)
        )

        pygame.draw.rect(
            surface, BROWN,
            (x, 108, 24, 27), 1
        )

    # SMALL CLOCK HAND

    def draw_pointer(self, surface):

        draw_pixel_art(
            surface,
            POINTER_PIXELS,
            (225, 121)
        )

    # FOLDED EMPTY GLOVE

    def draw_glove(self, surface):

        draw_pixel_art(
            surface,
            GLOVE_PIXELS,
            (254, 121)
        )

    # SMALL ANTIQUE KNIFE

    def draw_knife(self, surface):

        if self.puzzle.solved:
            return

        draw_pixel_art(
            surface,
            KNIFE_PIXELS,
            (283, 121)
        )

    # PUZZLE OBJECT DISPLAY

    def draw_objects(self, surface):

        # Floor shadow

        pygame.draw.ellipse(
            surface, BLACK,
            (210, 144, 88, 13)
        )

        # Table structure

        pygame.draw.rect(
            surface, WOOD_DARK,
            (210, 108, 88, 44)
        )

        # Front wooden panels

        pygame.draw.rect(
            surface, DARK,
            (214, 140, 80, 9)
        )

        pygame.draw.rect(
            surface, WOOD_LIGHT,
            (216, 142, 76, 5), 1
        )

        # Dark tabletop

        pygame.draw.rect(
            surface, BLACK,
            (210, 104, 88, 35)
        )

        pygame.draw.rect(
            surface, WOOD_LIGHT,
            (212, 106, 84, 31)
        )

        pygame.draw.rect(
            surface, DARK,
            (214, 107, 80, 29)
        )

        # Decorative frame

        pygame.draw.rect(
            surface, BROWN,
            (212, 106, 84, 31), 1
        )

        # Individual display pads

        for x in (213, 242, 271):

            self.draw_object_pad(
                surface, x
            )

        # Small pixel art objects

        self.draw_pointer(surface)

        self.draw_glove(surface)

        self.draw_knife(surface)

        # Selected object highlight

        if self.selected_item:

            rect = self.objects[
                self.selected_item
            ]

            pygame.draw.rect(
                surface,
                IVORY,
                (
                    rect.x,
                    106,
                    rect.width,
                    31
                ),
                1
            )

            for x in (
                rect.x,
                rect.right - 3
            ):

                pygame.draw.rect(
                    surface,
                    PORCELAIN_LIGHT,
                    (x, 106, 3, 3)
                )

                pygame.draw.rect(
                    surface,
                    PORCELAIN_LIGHT,
                    (x, 134, 3, 3)
                )

    # SUPERNATURAL AFTERMATH

    def draw_aftermath(self, surface):

        if not self.puzzle.solved:
            return

        stains = [
            (145, 145, 4, 3),
            (152, 150, 2, 2),
            (164, 147, 3, 2),
            (174, 153, 2, 1),
            (155, 157, 3, 2)
        ]

        for stain in stains:

            pygame.draw.ellipse(
                surface,
                (68, 31, 29),
                stain
            )

    # DETERIORATION

    def draw_wall_damage(self, surface):

        if self.puzzle.errors == 0:
            return

        for x in (40, 80, 220, 260):

            pygame.draw.lines(
                surface,
                DARK,
                False,
                [
                    (x, 22),
                    (x + 3, 38),
                    (x - 2, 53),
                    (x + 6, 70)
                ],
                2
            )

    # COMPLETE SCENE

    def draw(self, surface):

        # Supernatural blackout

        if pygame.time.get_ticks() < self.blackout_until:

            surface.fill((10, 9, 7))

            return

        self.draw_room(surface)

        self.draw_portrait(surface, 35, 24)

        self.draw_portrait(surface, 255, 24)

        self.draw_clock(surface)

        self.draw_tea_table(surface)

        self.draw_objects(surface)

        self.draw_aftermath(surface)

        self.draw_wall_damage(surface)

        # Official Lia sprite

        self.player.draw(surface)

        # Cinematic effects

        self.film.apply(
            surface,
            damaged=self.puzzle.errors > 0
        )

    # INTERACTION SYSTEM

    def get_nearby_object(self):

        area = self.player.rect.inflate(
            20, 20
        )

        nearby = [
            name
            for name, rect in self.objects.items()
            if area.colliderect(rect)
        ]

        if not nearby:
            return None

        px, py = self.player.rect.center

        return min(
            nearby,
            key=lambda name: (
                self.objects[name].centerx - px
            ) ** 2 + (
                self.objects[name].centery - py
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

        # Examine or select object

        if key == pygame.K_e:

            if nearby == "clock":

                dialogue.start([
                    "Roubaram minhas mãos.",
                    "O metal é frio demais.",
                    "O tecido é vazio demais.",
                    "Ofereça-me uma mão que ainda guarde o calor de seus últimos instantes."
                ], speaker="Relógio")

            elif nearby in self.item_names:

                self.selected_item = nearby

                if nearby == "knife":

                    dialogue.start([
                        self.descriptions[nearby],
                        "Há algo estranho no meu reflexo...",
                        "Isso é apenas um jogo, não é?"
                    ])

                else:

                    dialogue.start([
                        self.descriptions[nearby],
                        "Talvez seja isso que o relógio queira."
                    ])

        # Confirm answer

        elif key == pygame.K_RETURN:

            if nearby != "clock":
                return

            if self.selected_item is None:

                dialogue.start([
                    "Preciso encontrar algo para oferecer."
                ])

                return

            result = self.puzzle.submit(
                self.selected_item
            )

            self.selected_item = None

            # Correct answer

            if result == "correct":

                self.blackout_until = (
                    pygame.time.get_ticks() + 1200
                )

                dialogue.start([
                    "...",
                    "O que aconteceu com o meu reflexo?",
                    "Isso doeu.",
                    "Por que eu consigo sentir dor aqui?",
                    "O relógio voltou a funcionar.",
                    "23h47... Preciso lembrar desse horário."
                ])

            # First mistake

            elif result == "retry":

                self.player.rect.topleft = (
                    154, 170
                )

                dialogue.start([
                    "ISSO NÃO É O QUE PROCURO.",
                    "Você ainda tem uma chance."
                ], speaker="Relógio")

            # Second mistake

            elif result == "failed":

                dialogue.start([
                    "Seu tempo acabou.",
                    "Agora você pertence a este lugar."
                ], speaker="Relógio")

    # HIGH-RESOLUTION INTERFACE

    def draw_ui(self, surface, font, dialogue):

        if pygame.time.get_ticks() < self.blackout_until:
            return

        width, height = surface.get_size()

        # Top cinematic HUD

        pygame.draw.rect(
            surface, BLACK,
            (0, 0, width, 44)
        )

        pygame.draw.line(
            surface, BROWN,
            (0, 43), (width, 43), 1
        )

        title = font.render(
            "CARTUCHO 01",
            True,
            CREAM
        )

        lives = font.render(
            f"Chances: {self.puzzle.attempts}/2",
            True,
            CREAM
        )

        surface.blit(
            title, (16, 10)
        )

        surface.blit(
            lives,
            (
                width - lives.get_width() - 16,
                10
            )
        )

        if dialogue.active:
            return

        # Selected object

        item = self.item_names.get(
            self.selected_item,
            "Nenhum"
        )

        pygame.draw.rect(
            surface, BLACK,
            (0, height - 70, width, 70)
        )

        pygame.draw.line(
            surface, BROWN,
            (0, height - 70),
            (width, height - 70), 1
        )

        text = font.render(
            f"Objeto: {item}",
            True,
            IVORY
        )

        surface.blit(
            text,
            (16, height - 62)
        )

        # Interaction instructions

        nearby = self.get_nearby_object()

        hint = "WASD / Setas - Explorar"

        if nearby == "clock":

            if self.selected_item:

                hint = "[E] Ouvir | [ENTER] Confirmar"

            else:

                hint = "[E] Examinar relógio"

        elif nearby in self.item_names:

            hint = "[E] Examinar e selecionar"

        label = font.render(
            hint,
            True,
            CREAM
        )

        surface.blit(
            label,
            (16, height - 32)
        )
