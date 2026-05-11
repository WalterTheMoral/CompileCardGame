from NamespaceFile import *

class Player:
    def __init__(self, stacks: List[Stack]) -> None:
        self.stacks: List[Stack] = stacks
        self.num_compiled: int = 0

        self.setup()


    def setup(self) -> None:
        self.draw_pile = []
        self.fill_draw()

        self.hand = []
        self.fill_hand()

        self.discard_pile = []

    def fill_draw(self) -> None:
        for stack in self.stacks:
            self.draw_pile.extend(CardFile.get_cards(stack.protocol))

        random.shuffle(self.draw_pile)

    def fill_hand(self) -> None:
        for _ in range(5): self.move_card(self.draw_pile, self.hand)

    def move_card(self, start_pile, end_pile, index=-1):
        end_pile.append(start_pile.pop(index))

    def check_cache(self) -> bool:
        return len(self.hand) > 5
