
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MovieIQ",
    page_icon="🎬",
    layout="wide"
)


# ==========================================
# LOAD DATASETS
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_data/movies_cleaned.csv")


@st.cache_data
def load_genre_data():
    return pd.read_csv("cleaned_data/movie_genres.csv")


def load_stats():
    return pd.read_csv("cleaned_data/statistical_results.csv")

df = load_data()
genre_df = load_genre_data()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🎬 MovieIQ")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Movie Explorer",
        "Financial Analysis",
        "Genre Analysis",
        "Statistical Insights"
    ]
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("🎬 MovieIQ")
    st.subheader("Predictive Analytics on Film Success")

    st.write("""
    Welcome to MovieIQ!

    Explore movie performance using budget, revenue,
    popularity, ratings, runtime and genres.
    Discover trends and patterns associated with movie success.
    """)

    st.divider()

    # Calculate Metrics
    total_movies = len(df)
    successful_movies = int(df["success"].sum())
    success_rate = (successful_movies / total_movies) * 100

    # Display Metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Movies", f"{total_movies:,}")
    col2.metric("Successful Movies", f"{successful_movies:,}")
    col3.metric("Success Rate", f"{success_rate:.1f}%")

    st.divider()

    st.subheader("About MovieIQ")

    st.write("""
    MovieIQ is a data analytics project that studies
    movie performance using Python and interactive visualizations.

    A movie is classified as successful when its revenue
    is greater than its production budget.

    Note: This is a simplified success measure and does not
    include marketing or distribution expenses.
    """)

    st.caption("MovieIQ | Movie Data Analysis and Visualization")


# ==========================================
# MOVIE EXPLORER PAGE
# ==========================================

elif page == "Movie Explorer":

    st.title("🎥 Movie Explorer")

    st.write("Search and explore movies from our dataset.")

    # Search Movie
    search = st.text_input("Search Movie by Title")

    # Success Filter
    status = st.selectbox(
        "Select Movie Status",
        ["All", "Successful", "Unsuccessful"]
    )

    # Genre Filter
    genre_options = ["All"] + sorted(
        genre_df["genre_name"].dropna().unique().tolist()
    )

    selected_genre = st.selectbox(
        "Select Movie Genre",
        genre_options
    )

    # Apply Filters
    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["title"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    if status == "Successful":
        filtered_df = filtered_df[
            filtered_df["success"] == 1
        ]

    elif status == "Unsuccessful":
        filtered_df = filtered_df[
            filtered_df["success"] == 0
        ]

    if selected_genre != "All":

        genre_movie_ids = genre_df[
            genre_df["genre_name"] == selected_genre
        ]["movie_id"]

        filtered_df = filtered_df[
            filtered_df["movie_id"].isin(genre_movie_ids)
        ]

    # Display Results
    st.subheader("Movie Results")

    st.write("Movies Found:", len(filtered_df))

    st.dataframe(
        filtered_df[
            [
                "title",
                "budget",
                "revenue",
                "popularity",
                "vote_average",
                "runtime",
                "success_label"
            ]
        ],
        use_container_width=True
    )
        # Download Filtered Movie Data
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Movie Data as CSV",
        data=csv,
        file_name="MovieIQ_Filtered_Movies.csv",
        mime="text/csv"
    )

# ==========================================
# FINANCIAL ANALYSIS PAGE
# ==========================================

elif page == "Financial Analysis":

    st.title("📊 Financial Performance Analysis")

    # Movie Status Filter
    selected_status = st.selectbox(
        "Select Movie Status",
        ["All", "Successful", "Unsuccessful"]
    )

    # Genre Filter
    genre_options = ["All"] + sorted(
        genre_df["genre_name"].dropna().unique().tolist()
    )

    selected_genre = st.selectbox(
        "Select Genre for Financial Analysis",
        genre_options
    )

    # Filter Dataset
    financial_df = df.copy()

    if selected_status != "All":
        financial_df = financial_df[
            financial_df["success_label"] == selected_status
        ]

    # Apply Genre Filter
    if selected_genre != "All":

        genre_movie_ids = genre_df[
            genre_df["genre_name"] == selected_genre
        ]["movie_id"]

        financial_df = financial_df[
            financial_df["movie_id"].isin(genre_movie_ids)
        ]

    # Financial KPIs
    total_filtered = len(financial_df)

    avg_budget = financial_df["budget"].mean()

    avg_revenue = financial_df["revenue"].mean()

    # Display Financial KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Movies Displayed",
        f"{total_filtered:,}"
    )

    col2.metric(
    "Average Budget",
    f"{avg_budget / 1_000_000:.2f}M"
)

    col3.metric(
        "Average Revenue",
        f"{avg_revenue / 1_000_000:.2f}M"
    )

    st.divider()

    fig = px.scatter(
        financial_df,
        x="budget",
        y="revenue",
        color="success_label",
        hover_name="title",
        title="Movie Budget vs Revenue",
        color_discrete_map={
            "Successful": "#17365D",
            "Unsuccessful": "#8EC5E8"
        },
        category_orders={
            "success_label": ["Successful", "Unsuccessful"]
        },
        labels={
            "budget": "Movie Budget",
            "revenue": "Movie Revenue",
            "success_label": "Movie Status"
        }
    )

    st.plotly_chart(fig, use_container_width=True)
    st.divider()

    # Average Revenue by Genre
    st.subheader("Average Revenue by Genre")

    merged_financial_df = pd.merge(
        financial_df,
        genre_df,
        on="movie_id",
        how="inner"
    )
    genre_revenue = merged_financial_df.groupby(
        "genre_name"
    )["revenue"].mean().reset_index()

    genre_revenue = genre_revenue.sort_values(
        by="revenue",
        ascending=False
    )

    fig2 = px.bar(
        genre_revenue,
        x="genre_name",
        y="revenue",
        title="Average Revenue Across Movie Genres",
        color="revenue",
        labels={
            "genre_name": "Movie Genre",
            "revenue": "Average Revenue"
        }
    )

    st.plotly_chart(fig2, use_container_width=True)

# ==========================================
# GENRE ANALYSIS PAGE
# ==========================================

elif page == "Genre Analysis":

    st.title("🎭 Genre Analysis")

    # Merge Genre and Movie Data
    merged_df = pd.merge(
        genre_df,
        df[["movie_id", "revenue"]],
        on="movie_id",
        how="inner"
    )

    # Calculate Average Revenue
    genre_revenue = merged_df.groupby(
        "genre_name"
    )["revenue"].mean().reset_index()

    genre_revenue = genre_revenue.sort_values(
        by="revenue",
        ascending=False
    )

    # Genre-wise Revenue Chart
    fig = px.bar(
        genre_revenue,
        x="genre_name",
        y="revenue",
        title="Average Revenue by Movie Genre",
        labels={
            "genre_name": "Movie Genre",
            "revenue": "Average Revenue"
        },
        color="revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Popularity and Rating Analysis
    st.subheader("⭐ Popularity & Rating Analysis")

    col1, col2 = st.columns(2)

    # Average Popularity
    popularity_data = df.groupby(
        "success_label"
    )["popularity"].mean().reset_index()

    with col1:

        fig1 = px.bar(
            popularity_data,
            x="success_label",
            y="popularity",
            title="Average Popularity by Movie Status",
            color="success_label"
        )

        st.plotly_chart(fig1, use_container_width=True)

    # Average Rating
    rating_data = df.groupby(
        "success_label"
    )["vote_average"].mean().reset_index()

    with col2:

        fig2 = px.bar(
            rating_data,
            x="success_label",
            y="vote_average",
            title="Average Rating by Movie Status",
            color="success_label"
        )

        st.plotly_chart(fig2, use_container_width=True)


# ==========================================
# STATISTICAL INSIGHTS PAGE
# ==========================================

elif page == "Statistical Insights":

    st.title("📈 Statistical Insights")

    stats_df = load_stats()

    st.subheader("Statistical Test Results")

    st.dataframe(
        stats_df,
        use_container_width=True
    )

    st.divider()

      # Independent T-Test
    st.subheader("1. Independent T-Test")

    st.write(
        "This test compares the average popularity "
        "of successful and unsuccessful movies."
    )

    col1, col2 = st.columns(2)

    col1.metric("P-Value", "0.03968")
    col2.metric("Significance Level", "0.05")

    st.info(
        "Result: Statistically Significant. "
        "The p-value is less than 0.05."
    )

    st.success(
        "Conclusion: Successful movies have higher "
        "average popularity than unsuccessful movies "
        "in this dataset."
    )

    st.divider()

       # Chi-Square Test
    st.subheader("2. Chi-Square Test")

    st.write(
        "This test examines whether movie genre and "
        "success status are associated."
    )

    col1, col2 = st.columns(2)

    col1.metric("P-Value", "0.98807")
    col2.metric("Significance Level", "0.05")

    st.info(
        "Result: Not Statistically Significant. "
        "The p-value is greater than 0.05."
    )

    st.success(
        "Conclusion: There is no significant association "
        "between movie genre and success status in this dataset."
    )
