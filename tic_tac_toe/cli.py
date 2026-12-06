"""Command-line interface for Tic Tac Toe."""

from .game import Game
from .players import ComputerPlayer, HumanPlayer


def _ask(prompt: str, valid: set) -> str:
    while True:
        answer = input(prompt).strip().lower()
        if answer in valid:
            return answer
        print(f"Please enter one of: {', '.join(sorted(valid))}")


def main() -> None:
    print("=" * 30)
    print("      TIC TAC TOE")
    print("=" * 30)
    scores = {"X": 0, "O": 0, "Draws": 0}

    mode = _ask("\n1) Player vs Player\n2) Player vs Computer\nChoose mode (1/2): ", {"1", "2"})

    if mode == "1":
        p1 = HumanPlayer("Player 1", "X")
        p2 = HumanPlayer("Player 2", "O")
    else:
        level = _ask("Difficulty - (e)asy or (h)ard? ", {"e", "h"})
        difficulty = "easy" if level == "e" else "hard"
        p1 = HumanPlayer("You", "X")
        p2 = ComputerPlayer("Computer", "O", difficulty)

    while True:
        winner = Game(p1, p2).play()
        if winner:
            scores[winner.mark] += 1
        else:
            scores["Draws"] += 1
        print(f"\nScore -> X: {scores['X']} | O: {scores['O']} | Draws: {scores['Draws']}")
        if _ask("\nPlay again? (y/n): ", {"y", "n"}) == "n":
            print("Thanks for playing! 👋")
            break
        p1, p2 = p2, p1  # swap who goes first
        p1.mark, p2.mark = "X", "O"


if __name__ == "__main__":
    main()
