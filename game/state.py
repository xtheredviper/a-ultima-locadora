
from enum import Enum, auto


class GameState(Enum):

    STORE = auto()

    CARTRIDGE_ONE = auto()
    CARTRIDGE_TWO = auto()
    CARTRIDGE_THREE = auto()

    GOOD_ENDING = auto()
    BAD_ENDING = auto()
