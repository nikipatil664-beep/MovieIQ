import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_data/movies_cleaned.csv")

print("Dataset Loaded Successfully!")
print("Total Movies:", len(df))

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())
print(df.describe())

# Budget vs Revenue Analysis

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="budget",
    y="revenue"
)

plt.title("Movie Budget vs Revenue")
plt.xlabel("Budget")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig("cleaned_data/budget_vs_revenue.png")

plt.show()

# Genre Distribution Analysis

genre_df = pd.read_csv("cleaned_data/movie_genres.csv")

genre_counts = genre_df["genre_name"].value_counts()

plt.figure(figsize=(10, 6))

sns.barplot(
    x=genre_counts.index,
    y=genre_counts.values
)

plt.title("Number of Movies by Genre")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("cleaned_data/genre_distribution.png")

plt.show()

# Average Revenue by Genre

merged_df = pd.merge(
    genre_df,
    df[["movie_id", "revenue"]],
    on="movie_id",
    how="inner"
)

genre_revenue = merged_df.groupby(
    "genre_name"
)["revenue"].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=genre_revenue.index,
    y=genre_revenue.values
)

plt.title("Average Revenue by Genre")
plt.xlabel("Genre")
plt.ylabel("Average Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("cleaned_data/average_revenue_by_genre.png")
plt.show()

genre_revenue = merged_df.groupby(
    "genre_name"
)["revenue"].mean().sort_values(ascending=False)

print("\nAverage Revenue by Genre:")
print(genre_revenue)

# Popularity Analysis

popularity_analysis = df.groupby(
    "success_label"
)["popularity"].mean()

print("\nAverage Popularity by Success Status:")
print(popularity_analysis)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=popularity_analysis.index,
    y=popularity_analysis.values
)

plt.title("Average Popularity: Successful vs Unsuccessful Movies")
plt.xlabel("Movie Success")
plt.ylabel("Average Popularity")

plt.tight_layout()
plt.savefig("cleaned_data/popularity_analysis.png")
plt.show()

# Rating Analysis

rating_analysis = df.groupby(
    "success_label"
)["vote_average"].mean()

print("\nAverage Rating by Success Status:")
print(rating_analysis)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=rating_analysis.index,
    y=rating_analysis.values
)

plt.title("Average Rating: Successful vs Unsuccessful Movies")
plt.xlabel("Movie Success")
plt.ylabel("Average Rating")

plt.tight_layout()
plt.savefig("cleaned_data/rating_analysis.png")
plt.show()

# Runtime Distribution Analysis

print("\nRuntime Summary:")
print(df["runtime"].describe())

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="runtime",
    bins=25,
    kde=True
)

plt.title("Distribution of Movie Runtime")
plt.xlabel("Runtime (minutes)")
plt.ylabel("Number of Movies")

plt.tight_layout()
plt.savefig("cleaned_data/runtime_distribution.png")

plt.show()

# Correlation Analysis

numeric_cols = [
    "budget",
    "revenue",
    "popularity",
    "runtime",
    "vote_average",
    "success"
]

correlation = df[numeric_cols].corr()

print("\nCorrelation Matrix:")
print(correlation.round(2))

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Movie Data Correlation Matrix")

plt.tight_layout()
plt.savefig("cleaned_data/correlation_heatmap.png")

plt.show()