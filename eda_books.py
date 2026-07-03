import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("../books_dataset.csv")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 50)


print("\nFirst 5 Rows:")
print(df.head())


print("\nDataset Information:")
print(df.info())


print("\nData Types:")
print(df.dtypes)


print("\nMissing Values:")
print(df.isnull().sum())


print("\nDataset Shape:")
print(df.shape)


df["Price"] = df["Price"].str.extract(r'([\d.]+)').astype(float)

print("\nStatistical Summary:")
print(df.describe())


highest = df.loc[df["Price"].idxmax()]
print("\nHighest Priced Book:")
print(highest)


lowest = df.loc[df["Price"].idxmin()]
print("\nLowest Priced Book:")
print(lowest)


print("\nAverage Book Price: £", round(df["Price"].mean(), 2))


print("Median Book Price: £", round(df["Price"].median(), 2))


plt.figure(figsize=(8,5))
plt.hist(df["Price"], bins=8)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.grid(True)
plt.show()


top10 = df.sort_values(by="Price", ascending=False).head(10)

plt.figure(figsize=(10,6))
plt.bar(top10["Book Title"], top10["Price"])
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Book Title")
plt.ylabel("Price (£)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

print("\nEDA Completed Successfully!")

df.to_csv("eda_output.csv", index=False)

print("\nEDA dataset saved as 'eda_output.csv'")