"""Practical 21: Reasoning with certainty factors (MYCIN style, positive CFs)."""
RULES = [  # (conditions, conclusion, rule CF)
    (["fever", "cough"], "flu", 0.7),
    (["body_ache"], "flu", 0.4),
    (["cough", "sneezing"], "cold", 0.6),
]

def infer(evidence):
    result = {}
    for conditions, conclusion, rule_cf in RULES:
        cf = min(evidence.get(c, 0) for c in conditions) * rule_cf
        old = result.get(conclusion, 0)
        result[conclusion] = old + cf * (1 - old)
    return result

if __name__ == "__main__":
    evidence = {"fever": 0.9, "cough": 0.8, "body_ache": 0.6, "sneezing": 0.3}
    print("Evidence:", evidence)
    for name, cf in sorted(infer(evidence).items(), key=lambda x: -x[1]):
        print(f"{name}: certainty {cf:.3f}")
