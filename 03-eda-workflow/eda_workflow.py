"""
EDA in Python: the 10-step workflow before any ML model
-------------------------------------------------------
ProfsBook video: "EDA in Python: The 10-Step Workflow Before Any ML Model (+ Free Notebook)"
Dataset: the Titanic passenger data that ships with seaborn (891 passengers, 15 columns).

Run:  python eda_workflow.py        (saves the charts into ./figures)
"""
import os
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)
pd.set_option("display.width", 120)

# 1. Load and preview the data
df = sns.load_dataset("titanic")
print("1) Shape:", df.shape)
print(df.head(), "\n")

# 2. Check column data types
print("2) Data types:\n", df.dtypes, "\n")

# 3. Find missing values
missing = df.isna().sum().sort_values(ascending=False)
print("3) Missing values per column:\n", missing[missing > 0], "\n")
print("   Missing as % of rows:\n", (missing[missing > 0] / len(df) * 100).round(1), "\n")

# 4. Check for duplicate rows (and think before you delete them)
n_dup = df.duplicated().sum()
print(f"4) Rows that look like duplicates: {n_dup}")
print("   This copy of Titanic has no name or ticket columns, so two different passengers")
print("   with the same class, sex, age and fare look identical. They are real people, so we keep them.")
print("   With an ID column you would remove true duplicates with df.drop_duplicates().\n")

# 5. Summary statistics
print("5) Summary of numeric columns:\n", df.describe().round(2), "\n")

# 6. Look at distributions
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
sns.histplot(df["age"], kde=True, ax=axes[0]); axes[0].set_title("Age")
sns.histplot(df["fare"], kde=True, ax=axes[1]); axes[1].set_title("Fare")
plt.tight_layout(); plt.savefig("figures/06_distributions.png", dpi=120); plt.close()
print("6) Skewness: age", round(df["age"].skew(), 2), "| fare", round(df["fare"].skew(), 2), "\n")

# 7. Find outliers with the IQR rule
q1, q3 = df["fare"].quantile([0.25, 0.75]); iqr = q3 - q1
upper = q3 + 1.5 * iqr
outliers = df[df["fare"] > upper]
print(f"7) Fare outliers (above {upper:.1f}): {len(outliers)} rows, max fare {df['fare'].max():.1f}")
sns.boxplot(x=df["fare"]); plt.title("Fare"); plt.savefig("figures/07_fare_boxplot.png", dpi=120); plt.close()
print()

# 8. Correlation between numeric columns
corr = df.select_dtypes("number").corr().round(2)
print("8) Correlation with survived:\n", corr["survived"].sort_values(), "\n")
sns.heatmap(corr, annot=True, cmap="YlGnBu", fmt=".2f"); plt.tight_layout()
plt.savefig("figures/08_correlation.png", dpi=120); plt.close()

# 9. Check the target class balance
print("9) Survived counts:\n", df["survived"].value_counts())
print("   Survived share:\n", df["survived"].value_counts(normalize=True).round(3), "\n")
print("   Survival rate by sex:\n", df.groupby("sex")["survived"].mean().round(3), "\n")
print("   Survival rate by class:\n", df.groupby("pclass")["survived"].mean().round(3), "\n")

# 10. Write down what you found
print("10) Findings:")
print(f"   - deck is {missing['deck'] / 891 * 100:.0f}% missing; age is {missing['age'] / 891 * 100:.0f}% missing")
print(f"   - {n_dup} rows look like duplicates but are different passengers, so they stay")
print(f"   - fare is right-skewed with {len(outliers)} high outliers")
print("   - sex and class are strongly linked to survival")
print("   - only 38% survived, so a model that always says \"died\" is already 62% accurate")
