"""Player classes: human (console input) and computer (AI)."""

from typing import Callable

from . import ai
from .board import Board


class Player:
    def __init__(self, name: str, mark: str) -> None:
        self.name = name
        self.mark = mark

    def get_move(self, board: Board, opponent_mark: str) -> int:
        raise NotImplementedError


class HumanPlayer(Player):
    def __init__(self, name: str, mark: str,
                 input_fn: Callable[[str], str] = input,
                 print_fn: Callable[..., None] = print) -> None:
        super().__init__(name, mark)
        self.input_fn = input_fn
        self.print_fn = print_fn

    def get_move(self, board: Board, opponent_mark: str) -> int:
        while True:
            raw = self.input_fn(f"{self.name} ({self.mark}), choose a cell (1-9): ").strip()
            if not raw.isdigit() or not 1 <= int(raw) <= 9:
                self.print_fn("Please enter a number from 1 to 9.")
                continue
            position = int(raw) - 1
            if position not in board.available_moves():
                self.print_fn("That cell is already taken. Try another.")
                continue
            return position


class ComputerPlayer(Player):
    """difficulty: 'easy' (random) or 'hard' (unbeatable minimax)."""

    def __init__(self, name: str, mark: str, difficulty: str = "hard") -> None:
        super().__init__(name, mark)
        if difficulty not in ("easy", "hard"):
            raise ValueError("difficulty must be 'easy' or 'hard'")
        self.difficulty = difficulty

    def get_move(self, board: Board, opponent_mark: str) -> int:
        if self.difficulty == "easy":
            return ai.random_move(board)
        return ai.best_move(board, self.mark, opponent_mark)
