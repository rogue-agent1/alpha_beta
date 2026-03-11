#!/usr/bin/env python3
"""Alpha-beta pruning for game trees — zero dependencies."""
import sys, math

def alpha_beta(node, depth, alpha, beta, maximizing, eval_fn, children_fn):
    if depth == 0 or not children_fn(node):
        return eval_fn(node), None
    best_move = None
    if maximizing:
        value = -math.inf
        for child in children_fn(node):
            v, _ = alpha_beta(child, depth-1, alpha, beta, False, eval_fn, children_fn)
            if v > value: value, best_move = v, child
            alpha = max(alpha, value)
            if alpha >= beta: break
        return value, best_move
    else:
        value = math.inf
        for child in children_fn(node):
            v, _ = alpha_beta(child, depth-1, alpha, beta, True, eval_fn, children_fn)
            if v < value: value, best_move = v, child
            beta = min(beta, value)
            if alpha >= beta: break
        return value, best_move

# Tic-tac-toe demo
def ttt_children(board):
    moves = []
    turn = 'X' if board.count('X') <= board.count('O') else 'O'
    for i in range(9):
        if board[i] == '.':
            b = list(board); b[i] = turn; moves.append(tuple(b))
    return moves

def ttt_winner(board):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in lines:
        if board[a] == board[b] == board[c] != '.': return board[a]
    return None

def ttt_eval(board):
    w = ttt_winner(board)
    if w == 'X': return 1
    if w == 'O': return -1
    return 0

def ttt_ch(board):
    if ttt_winner(board): return []
    return ttt_children(board)

def test():
    board = tuple('.' * 9)
    val, move = alpha_beta(board, 9, -math.inf, math.inf, True, ttt_eval, ttt_ch)
    assert val == 0, "Tic-tac-toe should be a draw with perfect play"
    assert move is not None
    # Test a winning position
    board = tuple('XXO' + 'OO.' + 'XX.')
    val, move = alpha_beta(board, 9, -math.inf, math.inf, True, ttt_eval, ttt_ch)
    print(f"Tic-tac-toe perfect play value: {val}")
    print("All tests passed!")

if __name__ == "__main__":
    test()
