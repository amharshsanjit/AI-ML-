"""Practical 28: Bias-variance tradeoff with trees of increasing depth."""
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=400, noise=0.35, random_state=1)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1)

print(f"{'depth':>5} {'train':>7} {'test':>7}")
for depth in [1, 2, 3, 5, 8, 12, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=1).fit(Xtr, ytr)
    print(f"{str(depth):>5} {m.score(Xtr, ytr):7.3f} {m.score(Xte, yte):7.3f}")
print("\nShallow tree: high bias (underfits). Very deep tree: high variance "
      "(train accuracy rises, test accuracy does not keep up).")
