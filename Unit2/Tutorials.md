# Unit 2 Tutorials (worked answers)
The sheet gives no specific state or diagram, so example ones are used. Replace them if your teacher gave others.

## Tutorial 4: Manhattan distance and Greedy Best-First
Start `123 / 4_6 / 758`, goal `123 / 456 / 78_`. Tile 5 is 1 move away, tile 8 is 1 move away, so h = 2.

| Step | Move of blank | State | h |
|---|---|---|---|
| Expand start | Up | 1_3/426/758 | 3 |
| | Down | 123/456/7_8 | **1** (chosen) |
| | Left | 123/_46/758 | 3 |
| | Right | 123/46_/758 | 3 |
| Expand chosen | Right | 123/456/78_ | **0** (goal) |

## Tutorial 5: Hill climbing
States in a line: A=2, B=4, C=7, D=5, E=3, F=6, G=10.
Start at A: A(2) -> B(4) -> C(7). C's neighbours are B=4 and D=5, both lower, so the search stops.
C is a local maximum; the global maximum is G=10.
Remedies: random restarts, sideways or random moves, simulated annealing.

## Tutorial 6: Map colouring as a CSP
- Variables: WA, NT, SA, Q, NSW, V, T
- Domain: {R, G, B}
- Constraints: WA≠NT, WA≠SA, NT≠SA, NT≠Q, SA≠Q, SA≠NSW, SA≠V, Q≠NSW, NSW≠V

Backtracking in order WA, NT, NSW, Q, SA, V, T (colours tried R, G, B):
1. WA=R, NT=G, NSW=R, Q=B
2. SA: R (WA), G (NT), B (Q) all clash. Backtrack to Q.
3. Q has no other value (R clashes with NSW, G with NT). Backtrack to NSW.
4. NSW=G, Q=R, SA=B, V=R, T=R. Solved.
