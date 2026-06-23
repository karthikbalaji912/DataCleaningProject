import pandas as pd
import matplotlib.pyplot as plt
import os

# Create graphs folder if not exists
os.makedirs("graphs", exist_ok=True)

# Load Dataset
df = pd.read_csv("dataset.csv")

print("Original Dataset")
print(df)

print("\nDataset Info")
print(df.info())

# -------------------------
# DATA CLEANING
# -------------------------

# Remove Duplicates
df = df.drop_duplicates()

# Fill Missing Values
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Outlier Removal using IQR
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - (1.5 * IQR)
upper = Q3 + (1.5 * IQR)

df = df[(df["Marks"] >= lower) & (df["Marks"] <= upper)]

print("\nCleaned Dataset")
print(df)

# Save cleaned data
df.to_csv("cleaned_dataset.csv", index=False)

# -------------------------
# VISUALIZATION 1
# -------------------------

plt.figure(figsize=(6,4))
plt.hist(df["Marks"])
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.savefig("graphs/histogram.png")
plt.close()

# -------------------------
# VISUALIZATION 2
# -------------------------

plt.figure(figsize=(6,4))
plt.scatter(df["Study_Hours"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.savefig("graphs/scatterplot.png")
plt.close()

# -------------------------
# VISUALIZATION 3
# -------------------------

avg_marks = df.groupby("Gender")["Marks"].mean()

plt.figure(figsize=(6,4))
avg_marks.plot(kind="bar")
plt.title("Average Marks by Gender")
plt.ylabel("Marks")
plt.savefig("graphs/bargraph.png")
plt.close()

print("\nProject Completed Successfully!")
print("Graphs saved in graphs folder.")