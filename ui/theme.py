
import settings as cfg


# ORIGINAL INTERFACE

CLASSIC = {
    "background": cfg.DIALOGUE_BACKGROUND,
    "border": cfg.DIALOGUE_BORDER,
    "text": cfg.DIALOGUE_TEXT,
    "name": cfg.DIALOGUE_NAME,
    "hint": cfg.DIALOGUE_NAME,
    "shadow": (20, 23, 19)
}


# NEON STORE

NEON = {
    "background": (16, 13, 28),
    "border": (153, 69, 255),
    "text": (241, 233, 255),
    "name": (255, 71, 166),
    "hint": (69, 229, 233),
    "shadow": (8, 6, 15)
}


# ANOMALY

ANOMALY = {
    "background": (25, 21, 34),
    "border": (105, 67, 140),
    "text": (217, 207, 223),
    "name": (194, 124, 160),
    "hint": (130, 180, 181),
    "shadow": (12, 10, 18)
}


# COLLAPSE

COLLAPSE = {
    "background": (21, 27, 24),
    "border": (80, 90, 77),
    "text": (173, 179, 166),
    "name": (183, 121, 121),
    "hint": (129, 136, 123),
    "shadow": (8, 12, 10)
}


# CARTRIDGE ONE - SILENT CINEMA

FILM = {
    "background": (33, 28, 21),
    "border": (176, 154, 116),
    "text": (239, 227, 201),
    "name": (214, 197, 160),
    "hint": (176, 154, 116),
    "shadow": (15, 12, 9)
}


# CARTRIDGE TWO - FADED VHS

VHS = {
    "background": (40, 47, 48),
    "border": (119, 147, 141),
    "text": (209, 203, 187),
    "name": (207, 173, 184),
    "hint": (192, 201, 184),
    "shadow": (21, 27, 27)
}


# CARTRIDGE THREE - ORWELLIAN SURVEILLANCE

SURVEILLANCE = {
    "background": (17, 22, 20),
    "border": (129, 136, 123),
    "text": (173, 179, 166),
    "name": (194, 124, 124),
    "hint": (173, 179, 166),
    "shadow": (8, 12, 10)
}


# THEME SELECTOR

def get_theme(stage=None):

    if stage == "film":

        return FILM

    elif stage == "vhs":

        return VHS

    elif stage == "surveillance":

        return SURVEILLANCE

    elif stage in (0, 3):

        return NEON

    elif stage == 1:

        return ANOMALY

    elif stage == 2:

        return COLLAPSE

    return CLASSIC
