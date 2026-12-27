% Practical 1: Student-Course knowledge base
:- initialization(main, main).

% Facts
enrolled(ravi, ai). enrolled(ravi, dbms).
enrolled(priya, ai). enrolled(aman, os).

% Rule (clause)
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \== Y.

% Goals
main :-
    forall(enrolled(S, C), format("~w is enrolled in ~w~n", [S, C])),
    findall(S, enrolled(S, ai), AI), format("Students in AI: ~w~n", [AI]),
    findall(M, classmates(ravi, M), Ms), format("Classmates of Ravi: ~w~n", [Ms]).
