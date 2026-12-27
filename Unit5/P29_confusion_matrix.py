"""Practical 29: Accuracy from a confusion matrix."""
actual    = [1,1,1,1,0,0,0,0,1,0,1,0]
predicted = [1,1,0,1,0,1,0,0,1,0,1,0]

pairs = list(zip(actual, predicted))
tp = pairs.count((1, 1)); tn = pairs.count((0, 0))
fp = pairs.count((0, 1)); fn = pairs.count((1, 0))

print("              Pred +  Pred -")
print(f"Actual +      {tp:6}  {fn:6}")
print(f"Actual -      {fp:6}  {tn:6}")
print(f"Accuracy = {(tp + tn) / len(pairs):.2%}")
