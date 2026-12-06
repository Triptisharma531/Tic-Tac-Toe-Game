"""Game loop for Tic Tac Toe."""

from typing import Callable, Optional

from .board import Board
from .players import Player


class Game:
    def __init__(self, player_x: Player, player_o: Player,
                 print_fn: Callable[..., None] = print) -> None:
        self.board = Board()
        self.players = [player_x, player_o]
        self.print = print_fn

    def play(self) -> Optional[Player]:
        """Run one game. Returns the winning Player, or None for a draw."""
        turn = 0
        while not self.board.is_over():
            player = self.players[turn % 2]
            opponent = self.players[(turn + 1) % 2]
            self.print("\n" + str(self.board) + "\n")
            move = player.get_move(self.board, opponent.mark)
            self.board.make_move(move, player.mark)
            turn += 1

        self.print("\n" + str(self.board) + "\n")
        winner_mark = self.board.winner()
        if winner_mark:
            winner = next(p for p in self.players if p.mark == winner_mark)
            self.print(f"🎉 {winner.name} ({winner.mark}) wins!")
            return winner
        self.print("It's a draw!")
        return None
