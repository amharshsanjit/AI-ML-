% Practical 10: Simulated annealing versus hill climbing
:- initialization(main, main).

% Index 0..11. Local maximum at 2 (value 7), global maximum at 9 (value 15)
val(I, V) :- I >= 0, nth0(I, [1,4,7,5,3,4,8,11,13,15,9,2], V), !.

hill(X, B) :-
    val(X, V),
    (   member(D, [1,-1]), Y is X + D, val(Y, W), W > V
    ->  hill(Y, B) ; B = X ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best0, Best) :-
    random_member(Step, [-1,1]), Y is X + Step,
    val(X, V),
    (   val(Y, W), D is W - V, (D >= 0 ; random_float < exp(D / T))
    ->  N = Y ; N = X ),
    val(N, VN), val(Best0, VB),
    (   VN > VB -> B1 = N ; B1 = Best0 ),
    T1 is T * 0.99,
    anneal(N, T1, B1, Best).

main :-
    set_random(seed(42)),
    hill(0, H), val(H, HV), format("Hill climbing: index ~w value ~w~n", [H, HV]),
    anneal(0, 20.0, 0, S), val(S, SV),
    format("Simulated annealing: index ~w value ~w~n", [S, SV]).
