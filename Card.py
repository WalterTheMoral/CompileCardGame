from NamespaceFile import *

class Card:
    def __init__(self, points: int, protocol: Protocols,
                 persistent: List[Command],
                 immediate: List[Command],
                 auxiliary: List[Command]) -> None:
        self.points = points
        self.protocol = protocol

        self.is_flipped = False

        self.persistent = persistent
        self.immediate = immediate
        self.auxiliary = auxiliary


