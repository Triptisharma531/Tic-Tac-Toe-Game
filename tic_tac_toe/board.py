"""Board logic for Tic Tac Toe."""

from typing import List, Optional, Tuple

EMPTY = " "

WIN_LINES: List[Tuple[int, int, int]] = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


class Board:
    """A 3x3 Tic Tac Toe board. Positions are numbered 1-9 for players
    (left-to-right, top-to-bottom) and 0-8 internally."""

    def __init__(self) -> None:
        self.cells: List[str] = [EMPTY] * 9

    def available_moves(self) -> List[int]:
        return [i for i, c in enumerate(self.cells) if c == EMPTY]

    def make_move(self, position: int, mark: str) -> None:
        if not 0 <= position < 9:
            raise ValueError("Position must be between 0 and 8.")
        if self.cells[position] != EMPTY:
            raise ValueError("That cell is already taken.")
        self.cells[position] = mark

    def undo_move(self, position: int) -> None:
        self.cells[position] = EMPTY

    def winning_line(self) -> Optional[Tuple[int, int, int]]:
        for a, b, c in WIN_LINES:
            if self.cells[a] != EMPTY and self.cells[a] == self.cells[b] == self.cells[c]:
                return (a, b, c)
        return None

    def winner(self) -> Optional[str]:
        line = self.winning_line()
        return self.cells[line[0]] if line else None

    def is_full(self) -> bool:
        return EMPTY not in self.cells

    def is_over(self) -> bool:
        return self.winner() is not None or self.is_full()

    def __str__(self) -> str:
        def show(i: int) -> str:
            return self.cells[i] if self.cells[i] != EMPTY else str(i + 1)

        rows = [" " + " | ".join(show(r * 3 + c) for c in range(3)) for r in range(3)]
        return "\n---+---+---\n".join(rows)
