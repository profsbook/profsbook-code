"""
AI vs Machine Learning vs Deep Learning — the same task solved three ways
--------------------------------------------------------------------------
ProfsBook video: "AI vs Machine Learning vs Deep Learning, Explained (+ Free Python Code)"

Task: recognise handwritten digits (0-9) from tiny 8x8 images.
Dataset: scikit-learn's built-in "digits" dataset (1,797 images, copied from the UCI
"Optical Recognition of Handwritten Digits" data). No download needed.

  1. Rules (classic AI): a human writes the decision rules by hand.
  2. Machine learning: a model learns the rules from examples (decision tree, logistic regression).
  3. Deep learning: a small convolutional neural network learns its own features from raw pixels.

Run:  python ai_ml_dl.py
"""
import numpy as np
import torch
import torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

SEED = 0
np.random.seed(SEED); torch.manual_seed(SEED)

# ------------------------------------------------------------------ data
digits = load_digits()
X, y = digits.images, digits.target           # X: (1797, 8, 8), pixel values 0..16
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=SEED, stratify=y)
print(f"train images: {len(X_train)}   test images: {len(X_test)}\n")


# ------------------------------------------------------------------ 1. hand-written rules
def ink_features(img):
    """Three features a human might think of."""
    ink = img > 4                                   # which pixels are 'dark'
    total = ink.sum()                               # how much ink
    top, bottom = ink[:4].sum(), ink[4:].sum()      # ink in top half vs bottom half
    centre = ink[2:6, 3:5].sum()                    # ink in the middle of the image
    return total, top - bottom, centre

def rule_based(img):
    total, top_minus_bottom, centre = ink_features(img)
    if total < 20:                    # very little ink: a thin stroke
        return 1
    if centre <= 1 and total > 26:    # lots of ink but an empty middle: a loop
        return 0
    if top_minus_bottom > 6:          # heavy at the top
        return 7
    if top_minus_bottom < -6:         # heavy at the bottom
        return 6
    if total > 32:                    # lots of ink everywhere
        return 8
    return 2                          # otherwise, guess 2

rule_pred = np.array([rule_based(img) for img in X_test])
acc_rules = accuracy_score(y_test, rule_pred)
print(f"1) Hand-written rules        accuracy: {acc_rules:.3f}")


# ------------------------------------------------------------------ 2. machine learning
Xf_train = X_train.reshape(len(X_train), -1)   # flatten 8x8 -> 64 numbers
Xf_test = X_test.reshape(len(X_test), -1)

tree = DecisionTreeClassifier(max_depth=10, random_state=SEED).fit(Xf_train, y_train)
acc_tree = accuracy_score(y_test, tree.predict(Xf_test))
print(f"2a) Decision tree (learned rules) accuracy: {acc_tree:.3f}")

logreg = LogisticRegression(max_iter=5000).fit(Xf_train, y_train)
acc_lr = accuracy_score(y_test, logreg.predict(Xf_test))
print(f"2b) Logistic regression      accuracy: {acc_lr:.3f}")

print("\nThe first rules the decision tree learned by itself:")
print("\n".join(export_text(tree, max_depth=2, feature_names=[f"pixel_{r}_{c}" for r in range(8) for c in range(8)]).splitlines()[:8]))


# ------------------------------------------------------------------ 3. deep learning
class SmallCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(                       # learns its own features
            nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(),        # 16 x 8 x 8
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(),       # 32 x 8 x 8
            nn.MaxPool2d(2))                                 # 32 x 4 x 4
        self.classifier = nn.Sequential(nn.Flatten(), nn.Linear(32 * 4 * 4, 64), nn.ReLU(), nn.Linear(64, 10))

    def forward(self, x):
        return self.classifier(self.features(x))

to_tensor = lambda a: torch.tensor(a / 16.0, dtype=torch.float32).unsqueeze(1)   # (N, 1, 8, 8), scaled 0..1
Xt_train, Xt_test = to_tensor(X_train), to_tensor(X_test)
yt_train = torch.tensor(y_train)

model = SmallCNN()
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = nn.CrossEntropyLoss()
for epoch in range(30):
    model.train()
    perm = torch.randperm(len(Xt_train))
    for i in range(0, len(perm), 64):
        idx = perm[i:i + 64]
        opt.zero_grad(); loss = loss_fn(model(Xt_train[idx]), yt_train[idx]); loss.backward(); opt.step()

model.eval()
with torch.no_grad():
    acc_cnn = accuracy_score(y_test, model(Xt_test).argmax(1).numpy())
print(f"\n3) Small CNN (deep learning) accuracy: {acc_cnn:.3f}")

print("\nSummary")
for name, acc in [("Rules", acc_rules), ("Decision tree", acc_tree), ("Logistic regression", acc_lr), ("Small CNN", acc_cnn)]:
    print(f"  {name:20s} {acc:.3f}  " + "#" * int(acc * 40))
