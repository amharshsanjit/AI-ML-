% Practical 3: append, reverse, member, length
:- initialization(main, main).

app([], L, L).
app([H|T], L, [H|R]) :- app(T, L, R).

rev(L, R) :- rev(L, [], R).
rev([], A, A).
rev([H|T], A, R) :- rev(T, [H|A], R).

mem(X, [X|_]).
mem(X, [_|T]) :- mem(X, T).

len([], 0).
len([_|T], N) :- len(T, M), N is M + 1.

main :-
    app([1,2,3], [4,5], L), format("Appended: ~w~n", [L]),
    rev(L, R), format("Reversed: ~w~n", [R]),
    (mem(3, L) -> writeln('3 is a member') ; writeln('3 is not a member')),
    (mem(9, L) -> writeln('9 is a member') ; writeln('9 is not a member')),
    len(L, N), format("Length: ~w~n", [N]).
