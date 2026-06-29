import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("books_100_records_eda.csv")

# ---------------------------
# Graph 1 - Rating Distribution
# ---------------------------
plt.figure(figsize=(6,4))

df["Rating"].value_counts().sort_index().plot(
    kind="bar",
    color="skyblue"
)

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.close()

# ---------------------------
# Graph 2 - Price Distribution
# ---------------------------
plt.figure(figsize=(6,4))

plt.hist(df["Price"], bins=10)

plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("price_distribution.png")
plt.close()

# ---------------------------
# Graph 3 - Rating Pie Chart
# ---------------------------
plt.figure(figsize=(6,6))

df["Rating"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Book Rating Percentage")

plt.tight_layout()
plt.savefig("rating_pie_chart.png")
plt.close()

# ---------------------------
# Graph 4 - Top 10 Expensive Books
# ---------------------------
top_books = df.nlargest(10, "Price")

plt.figure(figsize=(8,5))

plt.barh(top_books["Title"], top_books["Price"])

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")

plt.tight_layout()
plt.savefig("top10_expensive_books.png")
plt.close()

print("All graphs saved successfully!")