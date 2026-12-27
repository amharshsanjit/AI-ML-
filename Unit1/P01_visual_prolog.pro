% Practical 1 in classic Visual Prolog 5.2 syntax
domains
  name, subject = symbol
predicates
  nondeterm enrolled(name, subject)
  nondeterm classmates(name, name)
clauses
  enrolled(ravi, ai).
  enrolled(ravi, dbms).
  enrolled(priya, ai).
  enrolled(aman, os).
  classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X <> Y.
goal
  classmates(ravi, Who).
