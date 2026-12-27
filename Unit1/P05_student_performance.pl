% Practical 5: Rule-based performance analysis
:- initialization(main, main).

marks(ravi, 88). marks(priya, 67). marks(aman, 32).
marks(neha, 91). marks(john, 45).

category(S, topper)  :- marks(S, M), M >= 75.
category(S, average) :- marks(S, M), M >= 40, M < 75.
category(S, fail)    :- marks(S, M), M < 40.

main :-
    forall((marks(S, M), category(S, C)), format("~w: ~w marks -> ~w~n", [S, M, C])).
