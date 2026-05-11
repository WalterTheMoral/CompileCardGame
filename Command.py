from NamespaceFile import *
import enum

class CommandType(enum):
    Draw = 1
    Discard = 2
    Delete = 3
    Return = 4
    Refresh = 5
    Rearrange = 6
    Flip = 7
    Play = 8
    Reveal = 9
    Shift = 10


class AffectedCards(enum):
    All = 1
    Opponent = 2
    Self = 3



class Command:
    def __init__(self, is_optional: bool,
                 type: CommandType,
                 affected_cards: AffectedCards,
                 choosing_player: int):
        self.is_optional = is_optional
        self.type = type
        self.affected_cards = affected_cards
        self.choosing_player = choosing_player


class EndCommand(Command):
    def __init__(self):
        super().__init__(False)

