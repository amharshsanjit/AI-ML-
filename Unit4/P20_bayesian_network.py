"""Practical 20: Burglary-Alarm Bayesian network using enumeration."""
from itertools import product

def p(true_prob, value):
    return true_prob if value else 1 - true_prob

ALARM = {(True, True): 0.95, (True, False): 0.94,
         (False, True): 0.29, (False, False): 0.001}

def joint(b, e, a, j, m):
    return (p(0.001, b) * p(0.002, e) * p(ALARM[b, e], a)
            * p(0.90 if a else 0.05, j) * p(0.70 if a else 0.01, m))

def query(var, evidence):
    total = {True: 0.0, False: 0.0}
    for values in product([True, False], repeat=5):
        w = dict(zip("BEAJM", values))
        if all(w[k] == v for k, v in evidence.items()):
            total[w[var]] += joint(*values)
    return total[True] / sum(total.values())

if __name__ == "__main__":
    print(f"P(J,M,A,~B,~E)     = {joint(False, False, True, True, True):.6f}")
    print(f"P(Burglary | J, M) = {query('B', {'J': True, 'M': True}):.4f}")
    print(f"P(Alarm | J, M)    = {query('A', {'J': True, 'M': True}):.4f}")
