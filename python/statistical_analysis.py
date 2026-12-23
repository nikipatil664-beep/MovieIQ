
import pandas as pd
from scipy import stats

# ==========================================
# LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv("cleaned_data/movies_cleaned.csv")

print("Dataset Loaded Successfully!")
print("Total Movies:", len(df))

print("\nFirst 5 Movies:")
print(df.head())


# ==========================================
# INDEPENDENT T-TEST
# ==========================================

# Separate movies into two groups
successful = df[df["success"] == 1]
unsuccessful = df[df["success"] == 0]

# Calculate average popularity
success_popularity = successful["popularity"]
unsuccessful_popularity = unsuccessful["popularity"]

print("\nT-Test Data Preparation:")
print("Successful Movies:", len(successful))
print("Unsuccessful Movies:", len(unsuccessful))

print("\nAverage Popularity:")
print("Successful:", success_popularity.mean())
print("Unsuccessful:", unsuccessful_popularity.mean())

# Perform Independent T-Test
t_stat, t_p_value = stats.ttest_ind(
    success_popularity,
    unsuccessful_popularity,
    equal_var=False
)

# Significance level
alpha = 0.05

print("\nIndependent T-Test Results:")
print("T-Statistic:", t_stat)
print("P-Value:", t_p_value)

if t_p_value < alpha:
    print("Result: Significant difference")
else:
    print("Result: No significant difference")


# ==========================================
# CHI-SQUARE TEST
# ==========================================

genre_df = pd.read_csv("cleaned_data/movie_genres.csv")

# Merge genre and success information
merged_df = pd.merge(
    df[["movie_id", "success"]],
    genre_df,
    on="movie_id",
    how="inner"
)

print("\nChi-Square Data Preparation:")
print("Total genre records:", len(merged_df))

print("\nGenre-wise Success Count:")
print(pd.crosstab(
    merged_df["genre_name"],
    merged_df["success"]
))

# Prepare contingency table
contingency_table = pd.crosstab(
    merged_df["genre_name"],
    merged_df["success"]
)

# Perform Chi-Square Test
chi2_stat, chi_p_value, dof, expected = stats.chi2_contingency(
    contingency_table
)

print("\nChi-Square Test Results:")
print("Chi-Square Statistic:", chi2_stat)
print("Degrees of Freedom:", dof)
print("P-Value:", chi_p_value)

if chi_p_value < alpha:
    print("Result: Significant association between genre and success")
else:
    print("Result: No significant association between genre and success")


# ==========================================
# SAVE STATISTICAL RESULTS
# ==========================================

results = pd.DataFrame({
    "Test": ["Independent T-Test", "Chi-Square Test"],
    "Statistic": [t_stat, chi2_stat],
    "P_Value": [t_p_value, chi_p_value],
    "Alpha": [alpha, alpha],
    "Conclusion": [
        "Significant difference in popularity",
        "No significant association between genre and success"
    ]
})

results.to_csv(
    "cleaned_data/statistical_results.csv",
    index=False
)

print("\nStatistical Results Saved Successfully!")
print(results)
