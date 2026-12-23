import pandas as pd

# Load dataset
df = pd.read_csv("dataset/movies.csv")

print("\nFirst 5 Movies:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

columns = ["budget", "revenue", "runtime", "popularity", "vote_average"]

print("\nInvalid Values Check:")
for col in columns:
    print(col, ":", (df[col] <= 0).sum())

print("\nTitle and Genre Checks:")
print("Blank titles:", df["title"].str.strip().eq("").sum())
print("Blank genres:", df["genres"].str.strip().eq("").sum())
print("Repeated movie titles:", df["title"].duplicated().sum())


print("\nSample Genre Values:")
print(df["genres"].head(10).to_string(index=False))


import ast

genre_lists = df["genres"].apply(ast.literal_eval)

print("\nMovies with Multiple Genres:")
print((genre_lists.apply(len) > 1).sum())

print("\nMaximum Genres in One Movie:")
print(genre_lists.apply(len).max())


# Create unique Movie ID
df.insert(0, "movie_id", range(1, len(df) + 1))

print("\nMovie ID Check:")
print(df[["movie_id", "title"]].head())


# Create Success Column
df["success"] = (df["revenue"] > df["budget"]).astype(int)

print("\nSuccess Distribution:")
print(df["success"].value_counts())

print("\nSuccess Labels:")
df["success_label"] = df["success"].map({
    1: "Successful",
    0: "Unsuccessful"
})

print(df[["title", "budget", "revenue", "success", "success_label"]].head())


# Save Cleaned Dataset
df.to_csv("cleaned_data/movies_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))


# Create Separate Movie Genres Dataset
genre_data = []

for index, row in df.iterrows():
    genres = ast.literal_eval(row["genres"])

    for genre in genres:
        genre_data.append({
            "movie_id": row["movie_id"],
            "genre_id": genre["id"],
            "genre_name": genre["name"]
        })

genre_df = pd.DataFrame(genre_data)

# Save Genre Dataset
genre_df.to_csv("cleaned_data/movie_genres.csv", index=False)

print("\nMovie Genres Dataset:")
print(genre_df.head())
print("Total genre records:", len(genre_df))

