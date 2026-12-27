% Practical 2: Arithmetic, factorial, Fibonacci
:- initialization(main, main).

factorial(0, 1).
factorial(N, F) :- N > 0, M is N - 1, factorial(M, G), F is N * G.

fib(N, F) :- fib(N, 0, 1, F).
fib(0, A, _, A) :- !.
fib(N, A, B, F) :- N > 0, M is N - 1, C is A + B, fib(M, B, C, F).

main :-
    X = 20, Y = 6,
    S is X + Y, D is X - Y, P is X * Y, Q is X / Y, I is X // Y, R is X mod Y,
    format("Sum=~w Diff=~w Product=~w Quotient=~4f IntDiv=~w Mod=~w~n", [S,D,P,Q,I,R]),
    factorial(5, F), format("Factorial of 5 = ~w~n", [F]),
    findall(T, (between(0, 9, K), fib(K, T)), Series),
    format("First 10 Fibonacci numbers: ~w~n", [Series]).
