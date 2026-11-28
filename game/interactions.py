
import pygame
import settings as cfg

from ui.theme import get_theme


# INTERACTABLE OBJECTS

INTERACTABLES = {
    "cartridges": pygame.Rect(
        268, 194, 28, 22
    ),

    "console": pygame.Rect(
        216, 40, 76, 40
    ),

    "exit": pygame.Rect(
        120, 224, 32, 16
    )
}


# NEARBY OBJECT DETECTION

def get_nearby_object(player):

    interaction_area = player.rect.inflate(
        cfg.INTERACTION_DISTANCE * 2,
        cfg.INTERACTION_DISTANCE * 2
    )

    for name, rect in INTERACTABLES.items():

        if interaction_area.colliderect(rect):

            return name

    return None


# INTERACTION HINT

def draw_interaction_hint(
    surface,
    player,
    font,
    stage=0
):

    if get_nearby_object(player) is None:
        return

    # Select visual theme
    theme = get_theme(stage)

    width, height = surface.get_size()

    scale_x = width / cfg.WIDTH

    scale_y = height / cfg.HEIGHT

    # High-resolution text
    text = font.render(
        "[E] Interagir",
        True,
        theme["hint"]
    )

    padding = 8

    # Create interaction box
    box = pygame.Rect(
        0,
        0,
        text.get_width() + padding * 2,
        text.get_height() + padding * 2
    )

    # Position above Lia
    box.midbottom = (
        int(player.rect.centerx * scale_x),
        int((player.rect.top - 5) * scale_y)
    )

    # Keep the box inside the window
    box.clamp_ip(surface.get_rect())

    # Neon glow
    if stage in (0, 3):

        glow = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        for spread, opacity in (
            (12, 10),
            (8, 20),
            (4, 35)
        ):

            pygame.draw.rect(
                glow,
                (*theme["border"], opacity),
                box.inflate(spread, spread),
                2
            )

        surface.blit(glow, (0, 0))

    # Shadow
    pygame.draw.rect(
        surface,
        theme["shadow"],
        box.move(3, 3)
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
        2
    )

    # Center text
    surface.blit(
        text,
        text.get_rect(
            center=box.center
        )
    )
