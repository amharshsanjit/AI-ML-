% Practical 4: College timetable
:- initialization(main, main).

% class(Day, Time, Subject, Faculty, Room)
class(monday,  '10:00', ai,   dr_sharma,  r101).
class(monday,  '11:00', dbms, prof_verma, r102).
class(tuesday, '10:00', os,   dr_khan,    r101).
class(tuesday, '11:00', ai,   dr_sharma,  lab1).

teaches(F, S) :- distinct(F-S, class(_, _, S, F, _)).

main :-
    writeln('Who teaches what:'),
    forall(teaches(F, S), format("  ~w teaches ~w~n", [F, S])),
    writeln('Classes in room r101:'),
    forall(class(D, T, S, F, r101), format("  ~w ~w ~w (~w)~n", [D, T, S, F])),
    writeln('Schedule of dr_sharma:'),
    forall(class(D, T, S, dr_sharma, R), format("  ~w ~w ~w in ~w~n", [D, T, S, R])).
