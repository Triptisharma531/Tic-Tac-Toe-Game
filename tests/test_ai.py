from tic_tac_toe.ai import best_move
from tic_tac_toe.board import Board
from tic_tac_toe.game import Game
from tic_tac_toe.players import ComputerPlayer


def test_ai_takes_winning_move():
    b = Board()
    for i, m in [(0, "O"), (1, "O"), (3, "X"), (4, "X")]:
        b.make_move(i, m)
    assert best_move(b, "O", "X") == 2


def test_ai_blocks_opponent():
    b = Board()
    for i, m in [(0, "X"), (1, "X"), (4, "O")]:
        b.make_move(i, m)
    assert best_move(b, "O", "X") == 2


def test_hard_ai_never_loses_to_random():
    for _ in range(20):
        x = ComputerPlayer("Random", "X", "easy")
        o = ComputerPlayer("Minimax", "O", "hard")
        winner = Game(x, o, print_fn=lambda *a, **k: None).play()
        assert winner is None or winner.mark == "O"


def test_hard_vs_hard_is_draw():
    x = ComputerPlayer("A", "X", "hard")
    o = ComputerPlayer("B", "O", "hard")
    assert Game(x, o, print_fn=lambda *a, **k: None).play() is None
