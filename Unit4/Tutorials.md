# Unit 4 Tutorials (worked answers)
Example data is used where the sheet gives none.

## Tutorial 10: Probabilities
P(D)=0.01, P(+|D)=0.90, P(+|¬D)=0.05
- P(+) = 0.90×0.01 + 0.05×0.99 = 0.0585
- P(D|+) = 0.009 / 0.0585 = 0.154
- P(D|−) = 0.001 / 0.9415 = 0.0011

## Tutorial 11: 2-level game tree
X to move (squares numbered 1-9):
```
X | O | X
O | X | 6
7 | 8 | O
```
Values: +1 X wins, 0 draw (found by playing out the last square).

```
                     MAX (X) = +1
        /                 |               \
     X at 6            X at 7           X at 8
     MIN = 0          wins: +1          MIN = 0
     /     \      (diagonal 3-5-7)      /     \
  O at 7  O at 8                     O at 6  O at 7
    0       +1                         +1      0
```
Optimal: X plays 7 and wins. If X played 6, O should play 7; if X played 8, O should play 7.

## Tutorial 12: Min-Max and Alpha-Beta
Min-Max: node 6 = min(0,+1) = 0; node 7 = +1; node 8 = min(+1,0) = 0; root = max(0,+1,0) = **+1**.

Alpha-Beta, left to right:
1. Node 6: leaves 0 and +1, value 0. α = 0.
2. Node 7: +1. α = 1.
3. Node 8: first leaf +1, β = 1. Since α ≥ β, leaf "O at 7" is **pruned**.

Root value +1, best move X at 7. One leaf is skipped.
