% Practical 6: BFS shortest path (fewest edges)
:- initialization(main, main).

edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,f). edge(e,f). edge(f,g).
link(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs(Start, Goal, Path) :- bfs_q([[Start]], Goal, [Start], R), reverse(R, Path).

bfs_q([[Goal|T]|_], Goal, _, [Goal|T]) :- !.
bfs_q([[N|T]|Queue], Goal, Visited, R) :-
    findall(M, (link(N, M), \+ memberchk(M, Visited)), Ms0),
    list_to_set(Ms0, Ms),
    findall([M,N|T], member(M, Ms), Paths),
    append(Queue, Paths, Queue1),
    append(Visited, Ms, Visited1),
    bfs_q(Queue1, Goal, Visited1, R).

main :-
    bfs(a, g, P), length(P, L), E is L - 1,
    format("Shortest path a to g: ~w (~w edges)~n", [P, E]).
