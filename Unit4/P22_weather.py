"""Practical 22: Naive Bayes weather prediction from humidity and temperature."""
from collections import Counter

DATA = [("high", "hot", "rain"), ("high", "mild", "rain"), ("high", "cool", "rain"),
        ("high", "hot", "no rain"), ("normal", "hot", "no rain"),
        ("normal", "mild", "no rain"), ("normal", "cool", "rain"),
        ("normal", "hot", "no rain"), ("high", "mild", "rain"),
        ("normal", "mild", "no rain")]

def predict(humidity, temp):
    scores = {}
    for c, n in Counter(row[2] for row in DATA).items():
        h = sum(r[0] == humidity and r[2] == c for r in DATA)
        t = sum(r[1] == temp and r[2] == c for r in DATA)
        scores[c] = n / len(DATA) * (h + 1) / (n + 2) * (t + 1) / (n + 3)  # Laplace
    total = sum(scores.values())
    return {c: s / total for c, s in scores.items()}

if __name__ == "__main__":
    for obs in [("high", "mild"), ("normal", "hot")]:
        probs = predict(*obs)
        print(obs, "->", max(probs, key=probs.get),
              {c: round(v, 3) for c, v in probs.items()})
