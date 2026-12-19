from pathlib import Path

import pandas as pd

data_dir = Path(__file__).parent

iris = pd.read_csv(data_dir/"I_iris.csv")
titanic = pd.read_csv(data_dir/"I_titanic.csv")

print("=== IRIS ===")
print("Shape:", iris.shape)
print("Columns:", list(iris.columns))
print(iris.head())
print("\nMissing values:")
print(iris.isna().sum())
print("\nSpecies counts:")
print(iris["species"].value_counts())
print("\nSummary stats:")
print(iris.describe().round(2))
print("\nAverage measurements by species:")
print(iris.groupby("species").mean(numeric_only=True).round(2))

print("\n=== TITANIC ===")
print("Shape:", titanic.shape)
print("Columns:", list(titanic.columns))
print(titanic.head())
print("\nMissing values:")
print(titanic.isna().sum())
print("\nOverall survival rate:", round(titanic["survived"].mean(), 3))
print("\nSurvival rate by sex:")
print(titanic.groupby("sex")["survived"].mean().round(3))
print("\nSurvival rate by class:")
print(titanic.groupby("pclass")["survived"].mean().round(3))
print("\nPassenger count by class:")
print(titanic["pclass"].value_counts().sort_index())
print("\nEmbarked counts (including missing):")
print(titanic["embarked"].value_counts(dropna=False))
