"""Train/test split and overfitting on Titanic with a decision tree (numbers used in Shorts S5 and S6)."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
df = pd.read_csv("titanic.csv")
X = pd.DataFrame({"pclass": df.pclass, "female": (df.sex == "female").astype(int), "age": df.age.fillna(df.age.median()),
                  "fare": df.fare, "sibsp": df.sibsp, "parch": df.parch})
y = df.survived
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
for depth in [1, 2, 3, 4, 5, 8, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(Xtr, ytr)
    print(f"depth={depth}: train {m.score(Xtr, ytr):.3f}  test {m.score(Xte, yte):.3f}")
print("train rows", len(Xtr), "test rows", len(Xte))
