"""Practical 25: Naive Bayes classifier (scikit-learn)."""
from sklearn.naive_bayes import GaussianNB

# [study hours, attendance %] -> 1 = pass, 0 = fail
X = [[1,40],[2,50],[2,45],[3,55],[5,70],[6,80],[7,85],[8,90]]
y = [0,0,0,0,1,1,1,1]

model = GaussianNB().fit(X, y)
for sample in ([2, 48], [6, 78], [4, 65]):
    probs = model.predict_proba([sample])[0]
    print(f"{sample}: {'Pass' if model.predict([sample])[0] else 'Fail'} "
          f"(P(fail)={probs[0]:.3f}, P(pass)={probs[1]:.3f})")
