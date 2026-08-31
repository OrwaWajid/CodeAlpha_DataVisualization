# CodeAlpha_DataVisualization

Data visualization project for the CodeAlpha Data Analytics Internship (Task 3).

## Dataset
COVID-19 Global Dataset (imdevskp, Kaggle) — daily country-level data on
confirmed cases, deaths, recovered, and active cases from Jan–Jul 2020.

## What it does
- Cleans and parses the dataset (date parsing, filtering)
- Visualizes confirmed case trends over time for 5 countries (line chart)
- Shows the top 10 countries by confirmed cases (bar chart)
- Shows global case distribution by WHO Region (pie chart)

## Key insights
- The US had by far the steepest case growth, pulling ahead of all other countries by mid-2020
- Brazil and India show the next-fastest growth trajectories
- [Add the WHO Region with the highest share from your pie chart]

## Tools used
- Python 3
- `pandas` — data loading and cleaning
- `matplotlib` / `seaborn` — visualizations (line, bar, pie charts)

## How to run
1. Install dependencies: `pip install pandas matplotlib seaborn`
2. Run the script: `py visualize.py`
3. Charts are saved as `confirmed_cases_trend.png`, `top10_countries.png`, and `region_distribution_pie.png`

git init
git add .
git commit -m "Initial commit - data visualization project"
git branch -M main
git remote add origin https://github.com/OrwaWajid/CodeAlpha_DataVisualization.git
git push -u origin main