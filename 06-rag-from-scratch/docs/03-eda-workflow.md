# 03 · EDA in Python: the 10-step workflow before any ML model

Code for the ProfsBook video **"EDA in Python: The 10-Step Workflow Before Any ML Model (+ Free Notebook)"**
Video: link coming soon

Exploratory data analysis (EDA) on the Titanic passenger data that ships with seaborn: 891 passengers, 15 columns.

## Run it
Open `eda_workflow.ipynb` in Jupyter, Google Colab or Kaggle and run the cells from top to bottom.
Or run the script, which saves the charts into `figures/`:
```bash
pip install -r requirements.txt
python eda_workflow.py
```

## The 10 steps
| # | Step | Main code |
|---|---|---|
| 1 | Load and preview | `df.head()`, `df.shape` |
| 2 | Check data types | `df.dtypes` |
| 3 | Find missing values | `df.isna().sum()` |
| 4 | Check duplicate rows | `df.duplicated().sum()` |
| 5 | Summary statistics | `df.describe()` |
| 6 | Look at distributions | `sns.histplot(..., kde=True)`, `.skew()` |
| 7 | Find outliers | IQR rule, `sns.boxplot()` |
| 8 | Correlation | `df.corr()`, `sns.heatmap()` |
| 9 | Target balance | `value_counts(normalize=True)`, `groupby().mean()` |
| 10 | Write down findings | plain notes |

## What we found
- `deck` is 77% missing and `age` is 20% missing.
- 107 rows look like duplicates, but this copy of the data has no names or ticket numbers, so they are different passengers. We keep them.
- `fare` is strongly right-skewed (skew 4.79), with 116 high outliers. They are real first-class fares, not errors.
- 74.2% of women survived and 18.9% of men. 63.0% of first class survived and 24.2% of third class.
- Only 38.4% survived, so a model that always predicts "did not survive" already gets 61.6% accuracy.

## Try this next
1. Fill missing ages with the median age for each class and sex, and compare the distribution before and after.
2. Log-transform `fare` and check the skew again.
3. Build a simple model and compare it with the 61.6% baseline.

Dataset: Titanic data as distributed with seaborn (`sns.load_dataset("titanic")`).
