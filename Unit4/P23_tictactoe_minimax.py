"""Practical 23: Tic-Tac-Toe with Min-Max. You are O, the computer is X."""
from functools import lru_cache

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def moves(b):
    return [i for i, c in enumerate(b) if c == " "]

def play(b, i, p):
    return b[:i] + p + b[i+1:]

@lru_cache(maxsize=None)
def minimax(b, player):
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if not moves(b):
        return 0
    nxt = "O" if player == "X" else "X"
    scores = [minimax(play(b, i, player), nxt) for i in moves(b)]
    return max(scores) if player == "X" else min(scores)

def best_move(b):
    return max(moves(b), key=lambda i: minimax(play(b, i, "X"), "O"))

def show(b):
    cells = [c if c != " " else str(i + 1) for i, c in enumerate(b)]
    print("\n--+---+--\n".join(" | ".join(cells[r:r+3]) for r in (0, 3, 6)), "\n")

def main():
    board, turn = " " * 9, "X"
    while not winner(board) and moves(board):
        if turn == "X":
            board = play(board, best_move(board), "X")
        else:
            show(board)
            choice = input("Your move (1-9): ").strip()
            if not choice.isdecimal() or int(choice) - 1 not in moves(board):
                print("Invalid move")
                continue
            board = play(board, int(choice) - 1, "O")
        turn = "O" if turn == "X" else "X"
    show(board)
    w = winner(board)
    print("Draw!" if not w else ("Computer wins!" if w == "X" else "You win!"))

if __name__ == "__main__":
    main()
