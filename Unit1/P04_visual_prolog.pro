% Practical 4 in classic Visual Prolog 5.2 syntax
domains
  day, time, subject, faculty, room = symbol
predicates
  nondeterm lecture(day, time, subject, faculty, room)
clauses
  lecture(monday,  "10:00", ai,   sharma, r101).
  lecture(monday,  "11:00", dbms, verma,  r102).
  lecture(tuesday, "10:00", os,   khan,   r101).
  lecture(tuesday, "11:00", ai,   sharma, lab1).
goal
  lecture(Day, Time, Subject, sharma, Room).
