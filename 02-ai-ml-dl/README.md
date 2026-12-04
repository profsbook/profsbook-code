# 02 · AI vs Machine Learning vs Deep Learning

Code for the ProfsBook video **"AI vs Machine Learning vs Deep Learning, Explained (+ Free Python Code)"**
▶️ Video: _link coming soon_

One task, three approaches: recognise handwritten digits (0–9) from tiny 8×8 images.

| Approach | What it is | Model in the code |
|---|---|---|
| **Rules (classic AI)** | A human writes the decision rules | `rule_based()` using ink amount, top-vs-bottom ink and centre ink |
| **Machine learning** | The model learns the rules from examples | Decision tree, logistic regression |
| **Deep learning** | A neural network learns its own features from raw pixels | Small convolutional neural network (PyTorch) |

## Run it
```bash
pip install -r requirements.txt
python ai_ml_dl.py
```
It runs in under a minute on a laptop CPU. You can also run it on Google Colab or Kaggle.

## Our results (test set of 450 images, seed 0)
| Approach | Accuracy |
|---|---|
| Hand-written rules | 0.236 |
| Decision tree | 0.858 |
| Logistic regression | 0.958 |
| Small CNN | 0.978 |

Your numbers may differ slightly on other machines or library versions.

## Try this next
1. Improve the hand-written rules. How high can you get before it becomes painful?
2. Change `max_depth` of the decision tree and watch accuracy change.
3. Train the CNN on only 100 images. Does deep learning still win?

## Dataset credit
scikit-learn's `load_digits`, a copy of the test set of the UCI "Optical Recognition of Handwritten Digits" dataset
(E. Alpaydin and C. Kaynak, 1998), licensed CC BY 4.0.
