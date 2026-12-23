
# MovieIQ – Film Success Analytics Dashboard

MovieIQ is a data analytics project that explores factors associated with movie success using movie budget, revenue, popularity, ratings, runtime, and genre data.

The project uses Python for data cleaning, exploratory data analysis, and statistical testing, along with Streamlit and Plotly to create an interactive dashboard.

## 🚀 Live Demo

Explore MovieIQ here: [MovieIQ Dashboard](https://movieiq-project-nikita.streamlit.app/)

## Features

- Data cleaning and preprocessing of 2,000 movie records.
- Exploratory Data Analysis (EDA).
- Financial analysis of movie budgets and revenues.
- Genre-wise revenue and popularity analysis.
- Comparison of successful and unsuccessful movies.
- Statistical analysis using:
  - Independent Welch's T-Test
  - Chi-Square Test
- Interactive dashboard with filters and KPIs.
- Movie search and CSV data export.

## Technologies Used

- Python
- Pandas
- SciPy
- Streamlit
- Plotly

## Project Structure

```text
MovieIQ/
│
├── dataset/
│   └── movies.csv
│
├── python/
│   ├── data_cleaning.py
│   ├── statistical_analysis.py
│   └── eda_analysis.py
│
├── cleaned_data/
│   ├── movies_cleaned.csv
│   ├── movie_genres.csv
│   └── statistical_results.csv
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Statistical Findings

- The Independent T-Test found a statistically significant difference in average popularity between successful and unsuccessful movies (p-value = 0.0397).
- The Chi-Square Test did not find sufficient evidence of an association between movie genre and success (p-value = 0.9881).

## Defining Movie Success

A movie is classified as successful when:

`Revenue > Budget`

Otherwise, it is classified as unsuccessful.

**Note:** This is a simplified definition. It does not account for marketing, distribution, or other production-related expenses.

## Running the Project

1. Clone the repository:

   ```bash
   git clone https://github.com/nikipatil664-beep/MovieIQ.git
   ```

2. Navigate to the project folder:

   ```bash
   cd MovieIQ
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the environment (Windows PowerShell):

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

6. Run the dashboard:

   ```bash
   python -m streamlit run app.py
   ```

The dashboard will open in your browser.

## Project Scope

MovieIQ currently focuses on data analytics, visualization, and statistical testing. It does not include a trained machine learning prediction model.

## 📸 Dashboard Preview

### 1. Home
![Home Dashboard](screenshots/home.png)

### 2. Movie Explorer
![Movie Explorer](screenshots/movie_explorer.png)

### 3. Financial Analysis
![Financial Analysis](screenshots/financial_analysis_1.png)

![Financial Analysis](screenshots/financial_analysis_2.png)

![Financial Analysis](screenshots/financial_analysis_3.png)

### 4. Genre Analysis
![Genre Analysis](screenshots/genre_analysis_1.png)

![Genre Analysis](screenshots/genre_analysis_2.png)

### 5. Statistical Insights
![Statistical Insights](screenshots/statistical_insights_1.png)

![Statistical Insights](screenshots/statistical_insights_2.png)