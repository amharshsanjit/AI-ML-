% Practical 12: N-Queens with backtracking
:- initialization(main, main).

queens(N, Qs) :- numlist(1, N, Rows), place(Rows, [], Qs).

place([], Qs, Qs).
place(Rows, Placed, Qs) :-
    select(Q, Rows, Rest), safe(Q, Placed, 1),
    place(Rest, [Q|Placed], Qs).

safe(_, [], _).
safe(Q, [P|Ps], D) :- abs(Q - P) =\= D, D1 is D + 1, safe(Q, Ps, D1).

show(N, Q) :-
    forall(between(1, N, C),
           ( (C =:= Q -> X = 'Q' ; X = '.'), format("~w ", [X]) )), nl.

main :-
    N = 8, once(queens(N, Qs)),
    format("Solution: ~w~n", [Qs]), maplist(show(N), Qs),
    aggregate_all(count, queens(N, _), Total),
    format("Total solutions for ~w queens: ~w~n", [N, Total]).
