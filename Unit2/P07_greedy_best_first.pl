% Practical 7: Greedy Best-First Search (orders by h only; not always optimal)
:- initialization(main, main).

edge(s,a,1). edge(s,b,4). edge(a,c,5). edge(a,d,12). edge(b,d,2).
edge(c,g,9). edge(d,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(d,3). h(g,0).

greedy([_-[G|P]|_], G, _, Path) :- !, reverse([G|P], Path).
greedy([_-[N|P]|Open], G, Closed, Path) :-
    findall(H-[M,N|P],
            (edge(N, M, _), \+ memberchk(M, Closed), h(M, H)), Kids),
    append(Open, Kids, All), keysort(All, Sorted),
    greedy(Sorted, G, [N|Closed], Path).

cost([_], 0).
cost([A,B|T], C) :- edge(A, B, W), cost([B|T], R), C is W + R.

main :-
    h(s, H), greedy([H-[s]], g, [], Path), cost(Path, C),
    format("Greedy path: ~w, cost = ~w~n", [Path, C]).
