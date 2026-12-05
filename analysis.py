"""Recreate annual and recession-period automobile sales comparisons."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("csv", type=Path)
parser.add_argument("--out", type=Path, default=Path("generated"))
args = parser.parse_args()
sales = pd.read_csv(args.csv)
args.out.mkdir(parents=True, exist_ok=True)
print(sales.groupby("Recession")["Automobile_Sales"].mean().round(2).to_string())

fig, ax = plt.subplots(figsize=(11, 5), layout="constrained")
sales.groupby("Year")["Automobile_Sales"].mean().plot(ax=ax)
ax.set(title="Average automobile sales by year", xlabel="Year", ylabel="Average sales")
fig.savefig(args.out / "annual-sales.png", dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 5), layout="constrained")
sales["Period"] = sales["Recession"].map({0: "Non-recession", 1: "Recession"})
sns.barplot(data=sales, x="Period", y="Automobile_Sales", hue="Vehicle_Type",
            order=["Non-recession", "Recession"], errorbar=None, ax=ax)
ax.set(title="Average sales by period and vehicle type", xlabel="Period", ylabel="Average sales")
fig.savefig(args.out / "sales-by-vehicle-type.png", dpi=150)
plt.close(fig)
