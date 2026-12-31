
import pandas as pd

# Load the dataset
df = pd.read_csv("Data/tips.csv")

# Display first 5 rows
print("FIRST FIVE ROWS:")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()

# Display dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# Display statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())


# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Count customers by day
print("\nCUSTOMERS BY DAY:")
print(df["day"].value_counts())

# Average tip by day
print("\nAVERAGE TIP BY DAY:")
print(df.groupby("day")["tip"].mean())

# Average bill by day
print("\nAVERAGE BILL BY DAY:")
print(df.groupby("day")["total_bill"].mean())

# Average tip by time
print("\nAVERAGE TIP BY TIME:")
print(df.groupby("time")["tip"].mean())

# Display duplicate records
print("\nDUPLICATE ROWS:")
print(df[df.duplicated(keep=False)])


import matplotlib.pyplot as plt
import seaborn as sns

# Set chart style
sns.set_style("whitegrid")

# Create histogram
plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="total_bill", bins=20, kde=True)

plt.title("Distribution of Restaurant Bills")
plt.xlabel("Total Bill Amount")
plt.ylabel("Number of Customers")

plt.tight_layout()

# Save chart
plt.savefig("Output/bill_distribution.png")

# Display chart
plt.show()


# Chart 2: Tips by Day

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="day", y="tip")

plt.title("Distribution of Tips by Day")
plt.xlabel("Day")
plt.ylabel("Tip Amount")

plt.tight_layout()

plt.savefig("Output/tips_by_day.png")

plt.show()


# Chart 3: Relationship Between Total Bill and Tip

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="time"
)

plt.title("Relationship Between Total Bill and Tip")
plt.xlabel("Total Bill Amount")
plt.ylabel("Tip Amount")

plt.tight_layout()

plt.savefig("Output/bill_vs_tip.png")

plt.show()


# Chart 4: Number of Customers by Day

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="day", hue="day", palette="Set2", legend=False)

plt.title("Number of Restaurant Visits by Day")
plt.xlabel("Day of the Week")
plt.ylabel("Number of Visits")

plt.tight_layout()

plt.savefig("Output/customers_by_day.png")

plt.show()

# Chart 5: Correlation Heatmap

plt.figure(figsize=(8, 5))

correlation = df[["total_bill", "tip", "size"]].corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("Output/correlation_heatmap.png")

plt.show()

# Insights and Observations

print("\n--- INSIGHTS AND OBSERVATIONS ---")

print("\n1. Customers by Day:")
print(df["day"].value_counts())

print("\n2. Average Tips by Day:")
print(df.groupby("day")["tip"].mean())

print("\n3. Relationship between Total Bill and Tip:")
print(df[["total_bill", "tip"]].corr())

print("\n4. Average Tip by Table Size:")
print(df.groupby("size")["tip"].mean())

print("\n5. Restaurant Visits by Time:")
print(df["time"].value_counts())