import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("books_data.csv")

# -----------------------------
# DATA CLEANING
# -----------------------------

# Clean Price column (fix encoding issues like Â£51.77)
df["Price"] = df["Price"].astype(str)  # ensure string
df["Price"] = df["Price"].str.extract(r'(\d+\.\d+)')  # extract only numbers
df["Price"] = df["Price"].astype(float)

# Convert rating text to numeric
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}
df["Rating"] = df["Rating"].map(rating_map)

# Drop rows with missing values (safety)
df = df.dropna()

# -----------------------------
# BASIC ANALYSIS
# -----------------------------

print("\n📌 First 5 rows:")
print(df.head())

print("\n📌 Dataset Info:")
print(df.info())

print("\n📌 Statistical Summary:")
print(df.describe())

# -----------------------------
# INSIGHTS
# -----------------------------

# 1. Average price by rating
avg_price_by_rating = df.groupby("Rating")["Price"].mean()
print("\n📊 Average Price by Rating:")
print(avg_price_by_rating)

# 2. Most expensive book
max_price = df.loc[df["Price"].idxmax()]
print("\n💰 Most Expensive Book:")
print(max_price)

# 3. Cheapest book
min_price = df.loc[df["Price"].idxmin()]
print("\n💸 Cheapest Book:")
print(min_price)

# -----------------------------
# VISUALIZATIONS
# -----------------------------

# 1. Price Distribution
plt.figure()
plt.hist(df["Price"])
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

# 2. Average Price vs Rating
plt.figure()
avg_price_by_rating.plot(kind="bar")
plt.title("Average Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price")
plt.show()

# 3. Count of Books per Rating
plt.figure()
df["Rating"].value_counts().sort_index().plot(kind="bar")
plt.title("Number of Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()

from datetime import datetime
df["Date"] = datetime.now()

df.to_csv("price_history.csv", mode='a', header=False, index=False)

df = pd.read_csv("price_history.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Example: track one product
product_name = df["Title"].iloc[0]
product_data = df[df["Title"] == product_name]

import matplotlib.pyplot as plt

plt.figure()
plt.plot(product_data["Date"], product_data["Price"])
plt.title(f"Price Trend: {product_name}")
plt.xlabel("Date")
plt.ylabel("Price")
plt.xticks(rotation=45)
plt.show()