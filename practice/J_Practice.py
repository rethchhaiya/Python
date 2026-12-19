
from pathlib import Path

import pandas as pd

data_dir = Path(__file__).parent
titanic = pd.read_csv(data_dir/"I_titanic.csv")

print("Missing before:")
print(titanic.isna().sum())

age_mean = titanic["age"].mean()
titanic["age"] = titanic["age"].fillna(age_mean)

embarked_mode = titanic["embarked"].mode()[0]
titanic["embarked"] = titanic["embarked"].fillna(embarked_mode)

titanic["sex"] = titanic["sex"].map({"male": 0, "female": 1})


def min_max(series):
    return (series - series.min()) / (series.max() - series.min())


def z_score(series):
    return (series - series.mean()) / series.std(ddof=0)


titanic["age_normalized"] = min_max(titanic["age"]).round(3)
titanic["fare_normalized"] = min_max(titanic["fare"]).round(3)
titanic["age_zscore"] = z_score(titanic["age"]).round(3)

print("\nMissing after:")
print(titanic.isna().sum())
print("\nAge filled with mean:", round(age_mean, 2))
print("Embarked filled with mode:", embarked_mode)
print("\nCleaned sample:")
columns = ["name", "sex", "age", "age_normalized", "age_zscore", "fare_normalized"]
print(titanic[columns].head())
print("\nAge mean/std:", round(titanic["age"].mean(), 2), round(titanic["age"].std(ddof=0), 2))

titanic.to_csv(data_dir/"J_titanic_clean.csv", index=False)
print("\nSaved J_titanic_clean.csv")
