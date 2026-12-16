# 07 · Machine learning for beginners: your first model in Python

Code for the ProfsBook video **"Machine Learning for Beginners: Train Your First Model in Python (Free Code)"**
Video: https://www.youtube.com/watch?v=9XNl19EAG5k

Predict who survived the Titanic with a decision tree, step by step: features, train/test split, baseline, training, confusion matrix, overfitting, feature importance, and two other models for comparison.

## Run it
```bash
pip install pandas scikit-learn
python first_model.py
```
Runs in a few seconds on a laptop, or free in Google Colab.

## Results (test set of 223 passengers, random_state 0)
| Model | Test accuracy |
|---|---|
| Always guess "died" (baseline) | 61.4% |
| Logistic regression | 76.7% |
| Decision tree, max_depth 4 | 79.4% |
| Random forest, 200 trees, max_depth 6 | 82.1% |

Decision tree confusion matrix: 133 deaths and 44 survivals predicted correctly; 42 survivors predicted as died; 4 deaths predicted as survived.

| max_depth | Train | Test |
|---|---|---|
| 1 | 79.2% | 77.1% |
| 4 | 84.7% | 79.4% |
| 8 | 90.4% | 75.3% |
| no limit | 98.5% | 77.6% |

## Try this next
1. Change `max_depth` and see if you can beat 79.4%.
2. Fill missing ages with the median for each class and sex instead of one median.
3. Add a feature, for example family size = sibsp + parch + 1.

## Dataset credit
Titanic data as shipped with seaborn (https://github.com/mwaskom/seaborn-data).
