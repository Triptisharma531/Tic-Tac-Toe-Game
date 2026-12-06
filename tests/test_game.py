from tic_tac_toe.game import Game
from tic_tac_toe.players import HumanPlayer


def make_human(name, mark, moves):
    it = iter(moves)
    return HumanPlayer(name, mark, input_fn=lambda _: next(it), print_fn=lambda *a, **k: None)


def test_x_wins_top_row():
    x = make_human("X", "X", ["1", "2", "3"])
    o = make_human("O", "O", ["4", "5"])
    winner = Game(x, o, print_fn=lambda *a, **k: None).play()
    assert winner is x


def test_invalid_input_is_retried():
    x = make_human("X", "X", ["abc", "0", "10", "1", "2", "3"])
    o = make_human("O", "O", ["1", "4", "5"])  # first "1" is taken -> retry
    winner = Game(x, o, print_fn=lambda *a, **k: None).play()
    assert winner is x
