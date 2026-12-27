% Practical 11: Map colouring CSP (Australia) with backtracking
:- initialization(main, main).

colour(red). colour(green). colour(blue).

solve([wa-WA, nt-NT, sa-SA, q-Q, nsw-NSW, v-V, t-T]) :-
    colour(WA),
    colour(NT), NT \== WA,
    colour(SA), SA \== WA, SA \== NT,
    colour(Q),  Q \== NT, Q \== SA,
    colour(NSW), NSW \== Q, NSW \== SA,
    colour(V),  V \== SA, V \== NSW,
    colour(T).

main :-
    once(solve(S)), forall(member(R-C, S), format("~w = ~w~n", [R, C])),
    aggregate_all(count, solve(_), N), format("Total solutions: ~w~n", [N]).
