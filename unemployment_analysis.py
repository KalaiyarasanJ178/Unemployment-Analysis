# ==========================================
# UNEMPLOYMENT ANALYSIS PROJECT
# ==========================================

# -------------------------------
# STEP 1 — Import Libraries
# -------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# STEP 2 — Load Dataset
# -------------------------------

df = pd.read_csv("data/unemployment.csv")

# -------------------------------
# STEP 3 — Clean Column Names
# -------------------------------

df.columns = df.columns.str.strip()

# -------------------------------
# STEP 4 — Show Dataset Info
# -------------------------------

print("\nFIRST 5 ROWS")
print(df.head())

print("\nDATASET INFO")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

# -------------------------------
# STEP 5 — Remove Missing Values
# -------------------------------

df = df.dropna()

# -------------------------------
# STEP 6 — Rename Columns
# -------------------------------

df.columns = [
    "Region",
    "Date",
    "Frequency",
    "Estimated_Unemployment_Rate",
    "Estimated_Employed",
    "Estimated_Labour_Participation_Rate",
    "Area"
]

# -------------------------------
# STEP 7 — Convert Date Column
# -------------------------------

df["Date"] = pd.to_datetime(df["Date"])

# -------------------------------
# STEP 8 — Basic Statistics
# -------------------------------

print("\nSTATISTICS")
print(df.describe())

# -------------------------------
# STEP 9 — Unemployment by Region
# -------------------------------

plt.figure(figsize=(12, 6))

sns.barplot(
    x="Region",
    y="Estimated_Unemployment_Rate",
    data=df
)

plt.xticks(rotation=90)

plt.title("Unemployment Rate by Region")

plt.show()

# -------------------------------
# STEP 10 — Covid Impact Analysis
# -------------------------------

plt.figure(figsize=(14, 6))

sns.lineplot(
    x="Date",
    y="Estimated_Unemployment_Rate",
    data=df
)

plt.title("Unemployment Rate Over Time")

plt.xlabel("Date")
plt.ylabel("Unemployment Rate")

plt.show()

# -------------------------------
# STEP 11 — Heatmap Correlation
# -------------------------------

numeric_df = df.select_dtypes(include=["float64", "int64"])

plt.figure(figsize=(8, 6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()

# -------------------------------
# STEP 12 — Area Comparison
# -------------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    x="Area",
    y="Estimated_Unemployment_Rate",
    data=df
)

plt.title("Urban vs Rural Unemployment")

plt.show()

# -------------------------------
# STEP 13 — Insights
# -------------------------------

print("\nPROJECT INSIGHTS")
print("- Covid period caused unemployment spikes.")
print("- Some regions show consistently higher unemployment.")
print("- Urban and rural unemployment patterns differ.")