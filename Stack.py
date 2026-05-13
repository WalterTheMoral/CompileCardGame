from NamespaceFile import *

class Stack:
    def __init__(self, protocol: Protocols):
        self.cards: List[Card] = []
        self.protocol: Protocols = protocol
        self.is_compiled: bool = False

    def append(self, card: Card) -> None:
        self.cards.append(card)

    def pop(self) -> Card:
        return self.cards.pop()
    
    def flip_card(self):
        self.cards[-1].is_flipped = not self.cards[-1].is_flipped