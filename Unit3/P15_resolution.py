"""Practical 15: First Order Logic resolution with unification.
A literal is (positive, predicate, args). Variables start with '?'."""
import itertools

def walk(t, s):
    while t in s:
        t = s[t]
    return t

def unify(a, b):
    s = {}
    for x, y in zip(a, b):
        x, y = walk(x, s), walk(y, s)
        if x == y:
            continue
        if x.startswith("?"):
            s[x] = y
        elif y.startswith("?"):
            s[y] = x
        else:
            return None
    return s

counter = itertools.count()

def rename(clause):
    n = next(counter)
    return [(p, name, tuple(f"{a}_{n}" if a.startswith("?") else a for a in args))
            for p, name, args in clause]

def resolvents(c1, c2):
    a, b = rename(c1), rename(c2)
    for i, (p1, n1, x) in enumerate(a):
        for j, (p2, n2, y) in enumerate(b):
            if n1 == n2 and p1 != p2:
                s = unify(x, y)
                if s is not None:
                    rest = a[:i] + a[i+1:] + b[:j] + b[j+1:]
                    yield frozenset((p, n, tuple(walk(t, s) for t in args))
                                    for p, n, args in rest)

def show(clause):
    return " v ".join(("" if p else "~") + f"{n}({','.join(a)})"
                      for p, n, a in clause) or "EMPTY CLAUSE"

def prove(kb, goal, limit=500):
    negated = frozenset([(not goal[0], goal[1], goal[2])])
    clauses, support = list(kb), [negated]   # set-of-support strategy
    seen = set(kb) | {negated}
    while support and len(seen) < limit:
        current = support.pop(0)
        clauses.append(current)
        for other in list(clauses):
            for r in resolvents(current, other):
                print(f"[{show(current)}] + [{show(other)}] => {show(r)}")
                if not r:
                    return True
                if r not in seen:
                    seen.add(r)
                    support.append(r)
    return False

if __name__ == "__main__":
    kb = [
        frozenset([(False, "Man", ("?x",)), (True, "Mortal", ("?x",))]),
        frozenset([(False, "Mortal", ("?y",)), (True, "Dies", ("?y",))]),
        frozenset([(True, "Man", ("Socrates",))]),
    ]
    ok = prove(kb, (True, "Dies", ("Socrates",)))
    print("Theorem proved: Dies(Socrates)" if ok else "Could not prove")
