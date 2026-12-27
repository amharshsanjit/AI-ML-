% Practical 8: A* search, f(n) = g(n) + h(n)
:- initialization(main, main).

edge(s,a,1). edge(s,b,4). edge(a,c,5). edge(a,d,12). edge(b,d,2).
edge(c,g,9). edge(d,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(d,3). h(g,0).   % admissible

astar([_-node(Goal,G,P)|_], Goal, _, Path, G) :- !, reverse(P, Path).
astar([_-node(N,G,P)|Open], Goal, Closed, Path, Cost) :-
    (   memberchk(N, Closed)
    ->  astar(Open, Goal, Closed, Path, Cost)
    ;   findall(F-node(M,G1,[M|P]),
                (edge(N, M, W), G1 is G + W, h(M, H), F is G1 + H), Kids),
        append(Open, Kids, All), keysort(All, Sorted),
        astar(Sorted, Goal, [N|Closed], Path, Cost)
    ).

main :-
    h(s, H), astar([H-node(s,0,[s])], g, [], Path, Cost),
    format("Optimal path: ~w, cost = ~w~n", [Path, Cost]).
