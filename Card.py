class Card:
    def __init__(self, points, protocol, persistent, immediate, auxiliary):
        self.points = points
        self.protocol = protocol

        self.is_flipped = False

        self.persistent = persistent
        self.immediate = immediate
        self.auxiliary = auxiliary


