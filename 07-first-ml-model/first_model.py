"""
Your first machine learning model in Python: predict Titanic survival with a decision tree.
Run:  pip install pandas scikit-learn   then   python first_model.py
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Load the data (891 passengers)
df = pd.read_csv("titanic.csv")

# 2. Features (what the model sees) and target (what it predicts)
X = pd.DataFrame({
    "pclass": df["pclass"],                          # ticket class 1, 2 or 3
    "female": (df["sex"] == "female").astype(int),   # text -> number
    "age": df["age"].fillna(df["age"].median()),     # fill 177 missing ages
    "fare": df["fare"],
    "sibsp": df["sibsp"],                            # siblings or spouses aboard
    "parch": df["parch"],                            # parents or children aboard
})
y = df["survived"]

# 3. Split: 75% to learn from, 25% kept aside to test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
print(f"train rows: {len(X_train)}, test rows: {len(X_test)}")

# 4. Baseline: always guess the most common answer
most_common = y_train.mode()[0]
baseline = accuracy_score(y_test, [most_common] * len(y_test))
print(f"baseline (always guess {most_common}): {baseline:.3f}")

# 5. Train a decision tree with at most 4 levels of questions
model = DecisionTreeClassifier(max_depth=4, random_state=0)
model.fit(X_train, y_train)
print(f"train accuracy: {model.score(X_train, y_train):.3f}")
print(f"test accuracy:  {model.score(X_test, y_test):.3f}")

# 6. Where is it wrong? Confusion matrix on the test set
tn, fp, fn, tp = confusion_matrix(y_test, model.predict(X_test)).ravel()
print(f"confusion matrix: correct died {tn}, wrongly said survived {fp}, wrongly said died {fn}, correct survived {tp}")

# 7. Deeper is not always better
for depth in [1, 2, 3, 4, 5, 8, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    print(f"  max_depth={depth}: train {m.score(X_train, y_train):.3f}, test {m.score(X_test, y_test):.3f}")

# 8. What did the model use most?
for name, imp in sorted(zip(X.columns, model.feature_importances_), key=lambda p: -p[1]):
    print(f"  {name:7s} {imp:.3f}")

# 9. The first questions the tree asks
print(export_text(model, feature_names=list(X.columns), max_depth=2))

# 10. Predict for two new passengers
new = pd.DataFrame({"pclass": [1, 3], "female": [1, 0], "age": [30, 30], "fare": [80, 8], "sibsp": [0, 0], "parch": [0, 0]})
for (_, row), p in zip(new.iterrows(), model.predict_proba(new)[:, 1]):
    who = "woman, 1st class" if row.female else "man, 3rd class"
    print(f"  {who}, age 30: {p:.0%} chance of survival")

# 11. Try two other models on the same split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
for name, m in [("random forest", RandomForestClassifier(n_estimators=200, max_depth=6, random_state=0)),
                ("logistic regression", LogisticRegression(max_iter=1000))]:
    m.fit(X_train, y_train)
    print(f"  {name}: test {m.score(X_test, y_test):.3f}")
