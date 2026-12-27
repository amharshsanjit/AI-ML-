% Practical 9: Hill climbing, maximise f(x) = -(x-7)^2 + 50
:- initialization(main, main).

f(X, Y) :- Y is -((X - 7) ** 2) + 50.

climb(X, Step, Best) :-
    f(X, V), L is X - Step, R is X + Step, f(L, VL), f(R, VR),
    (   VR > V, VR >= VL -> format("x=~2f f=~4f~n", [R, VR]), climb(R, Step, Best)
    ;   VL > V           -> format("x=~2f f=~4f~n", [L, VL]), climb(L, Step, Best)
    ;   Best = X ).

main :-
    climb(0, 0.5, X), f(X, V), format("Optimum: x=~2f, f(x)=~2f~n", [X, V]).
