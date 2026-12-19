import matplotlib

matplotlib.use("Agg")
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

data_dir = Path(__file__).parent
plots_dir = data_dir/"plots"
plots_dir.mkdir(exist_ok=True)

iris = pd.read_csv(data_dir/"I_iris.csv")
titanic = pd.read_csv(data_dir/"I_titanic.csv")

fig, ax = plt.subplots()
ax.hist(titanic["fare"], bins=10, edgecolor="black")
ax.set_title("Titanic Fare Distribution")
ax.set_xlabel("Fare")
ax.set_ylabel("Passengers")
fig.savefig(plots_dir/"fare_histogram.png", dpi=100)
plt.close(fig)

fig, ax = plt.subplots()
for species, group in iris.groupby("species"):
    ax.scatter(group["petal_length"], group["petal_width"], label=species)
ax.set_title("Iris Petal Length vs Petal Width")
ax.set_xlabel("Petal length (cm)")
ax.set_ylabel("Petal width (cm)")
ax.legend()
fig.savefig(plots_dir/"iris_scatter.png", dpi=100)
plt.close(fig)

fig, ax = plt.subplots()
survival = titanic.groupby("sex")["survived"].mean()
ax.bar(survival.index, survival.values, color=["steelblue", "salmon"])
ax.set_title("Titanic Survival Rate by Sex")
ax.set_xlabel("Sex")
ax.set_ylabel("Survival rate")
fig.savefig(plots_dir/"survival_by_sex.png", dpi=100)
plt.close(fig)

print("Saved plots to", plots_dir)
