"""Minimax AI (with alpha-beta pruning) for Tic Tac Toe."""

import random
from math import inf

from .board import Board


def _minimax(board: Board, current: str, me: str, opp: str,
             depth: int, alpha: float, beta: float) -> int:
    winner = board.winner()
    if winner == me:
        return 10 - depth
    if winner == opp:
        return depth - 10
    if board.is_full():
        return 0

    if current == me:
        best = -inf
        for move in board.available_moves():
            board.make_move(move, current)
            best = max(best, _minimax(board, opp, me, opp, depth + 1, alpha, beta))
            board.undo_move(move)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best

    best = inf
    for move in board.available_moves():
        board.make_move(move, current)
        best = min(best, _minimax(board, me, me, opp, depth + 1, alpha, beta))
        board.undo_move(move)
        beta = min(beta, best)
        if beta <= alpha:
            break
    return best


def best_move(board: Board, me: str, opp: str) -> int:
    """Return the optimal move index for `me`."""
    best_score, best = -inf, []
    for move in board.available_moves():
        board.make_move(move, me)
        score = _minimax(board, opp, me, opp, 1, -inf, inf)
        board.undo_move(move)
        if score > best_score:
            best_score, best = score, [move]
        elif score == best_score:
            best.append(move)
    return random.choice(best)


def random_move(board: Board) -> int:
    return random.choice(board.available_moves())
