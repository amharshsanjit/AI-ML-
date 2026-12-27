"""Practical 30: Rule-based loan approval with precision, recall and F1."""
# (monthly income, credit score, existing debt, actually repaid: 1/0)
DATA = [(60000,750,5000,1),(25000,600,10000,0),(45000,710,8000,1),
        (80000,680,40000,0),(35000,720,3000,1),(20000,550,2000,0),
        (50000,640,5000,1),(70000,790,10000,1),(32000,705,15000,0),
        (40000,690,4000,0)]

def approve(income, score, debt):
    return int(income >= 30000 and score >= 650 and debt / income < 0.4)

pairs = [(row[3], approve(*row[:3])) for row in DATA]
tp = pairs.count((1, 1)); fp = pairs.count((0, 1)); fn = pairs.count((1, 0))
precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
print(f"TP={tp} FP={fp} FN={fn} TN={pairs.count((0, 0))}")
print(f"Precision={precision:.3f} Recall={recall:.3f} F1={f1:.3f}")
