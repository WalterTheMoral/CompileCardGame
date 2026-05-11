from Game import *

class Card:
    def __init__(self, points: int, protocol: Protocols,
                 persistent: CommandGroup,
                 immediate: CommandGroup,
                 auxiliary: CommandGroup):
        self.points = points
        self.protocol = protocol

        self.is_flipped = False

        self.persistent = persistent
        self.immediate = immediate
        self.auxiliary = auxiliary


