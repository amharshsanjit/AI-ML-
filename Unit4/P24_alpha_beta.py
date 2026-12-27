"""Practical 24: Alpha-Beta pruning versus plain Min-Max."""
INF = float("inf")
TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]

def minimax(node, is_max, count):
    if isinstance(node, int):
        count[0] += 1
        return node
    values = [minimax(c, not is_max, count) for c in node]
    return max(values) if is_max else min(values)

def alphabeta(node, is_max, count, alpha=-INF, beta=INF):
    if isinstance(node, int):
        count[0] += 1
        return node
    best = -INF if is_max else INF
    for child in node:
        v = alphabeta(child, not is_max, count, alpha, beta)
        if is_max:
            best, alpha = max(best, v), max(alpha, v)
        else:
            best, beta = min(best, v), min(beta, v)
        if alpha >= beta:
            break
    return best

if __name__ == "__main__":
    for name, fn in [("Min-Max", minimax), ("Alpha-Beta", alphabeta)]:
        count = [0]
        print(f"{name}: value={fn(TREE, True, count)}, leaves evaluated={count[0]}")
