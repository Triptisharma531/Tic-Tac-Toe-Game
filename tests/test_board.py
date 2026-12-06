import pytest

from tic_tac_toe.board import Board


def test_new_board_is_empty():
    b = Board()
    assert len(b.available_moves()) == 9
    assert b.winner() is None
    assert not b.is_over()


def test_make_move_and_occupied_cell():
    b = Board()
    b.make_move(4, "X")
    assert b.cells[4] == "X"
    with pytest.raises(ValueError):
        b.make_move(4, "O")


def test_out_of_range_move():
    with pytest.raises(ValueError):
        Board().make_move(9, "X")


@pytest.mark.parametrize("line", [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                                  (0, 3, 6), (1, 4, 7), (2, 5, 8),
                                  (0, 4, 8), (2, 4, 6)])
def test_all_winning_lines(line):
    b = Board()
    for i in line:
        b.make_move(i, "X")
    assert b.winner() == "X"
    assert b.winning_line() == line
    assert b.is_over()


def test_draw():
    b = Board()
    for i, m in enumerate("XOXXOOOXX"):
        b.make_move(i, m)
    assert b.winner() is None
    assert b.is_full() and b.is_over()
