from NamespaceFile import *


class Game:
    def __init__(self):
        self.player_1 = None
        self.player_2 = None

        self.players: List[Player] = [self.player_1, self.player_2]

    def setPlayer(self, player_1_stacks: List[Stack], player_2_stacks: List[Stack]):
        self.player_1 = Player(player_1_stacks)
        self.player_2 = Player(player_2_stacks)

    def handle_command(self, player_index: int, commands: List[Command]):
        player: Player = self.players[player_index]
        opponent: Player = self.players[(player_index + 1) % 2]

        for command in commands:
            affected_player: Player = player if command.affected_cards == AffectedCards.Self else opponent
            match command.type:
                case CommandType.Discard | CommandType.Delete | CommandType.Return | CommandType.Flip:
                    chosen_index = self.get_chosen_card_or_stack(self.players[command.choosing_player], command)

                case CommandType.Rearrange | CommandType.Shift | CommandType.Play:
                    origin_index = self.get_chosen_card_or_stack(self.players[command.choosing_player], command)
                    target_index = self.get_chosen_card_or_stack(self.players[command.choosing_player], command)
                    if origin_index == target_index:
                        raise ValueError("פישלנו, אין קומפייל")

                case CommandType.Draw:
                    affected_player.move_card(affected_player.draw_pile, affected_player.hand)
                case CommandType.Discard:
                    affected_player.move_card(affected_player.draw_pile,
                                              affected_player.discard_pile,
                                              chosen_index)
                case CommandType.Delete:
                    affected_player.move_card(affected_player.stacks[chosen_index],
                                              affected_player.discard_pile)
                case CommandType.Return:
                    affected_player.move_card(affected_player.stacks[chosen_index],
                                              affected_player.hand)
                case CommandType.Play:
                    affected_player.move_card(affected_player.hand,
                                              affected_player.stacks[target_index],
                                              origin_index)

                case CommandType.Shift:
                    affected_player.move_card(affected_player.stacks[origin_index],
                                              affected_player.stacks[target_index])

                case CommandType.Rearrange:
                    origin_protocol = affected_player.stacks[origin_index].protocol
                    target_protocol = affected_player.stacks[origin_index].protocol

                    affected_player.stacks[origin_index].protocol = target_protocol
                    affected_player.stacks[target_index].protocol = origin_protocol

                case CommandType.Flip:
                    affected_player.stacks[chosen_index].flip_card()


    def get_chosen_card_or_stack(self, player: Player, command: Command) -> int:
        return 0 # TODO: Get Index From Player