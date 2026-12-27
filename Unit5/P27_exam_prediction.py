"""Practical 27: Exam result prediction from attendance and internal marks."""
from sklearn.tree import DecisionTreeClassifier, export_text

# [attendance %, internal marks out of 30]
X = [[90,26],[85,22],[80,20],[75,18],[95,28],[60,10],[50,12],[70,9],[40,8],[65,11]]
y = ["Pass"] * 5 + ["Fail"] * 5

model = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X, y)
print(export_text(model, feature_names=["attendance", "internal"]))
for s in ([88, 24], [55, 9], [78, 15]):
    print(f"Attendance {s[0]}%, internal {s[1]}: {model.predict([s])[0]}")
