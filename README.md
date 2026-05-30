# Tech Job Market Analysis

Exploratory analysis of data science job salaries and locations in the US using Python, SQL, and data visualization.

## Tools & Technologies
- Python (pandas, matplotlib)
- SQL (SQLite)
- Data source: Glassdoor / Kaggle (2021)

## Key Questions Answered
- Which data science job titles pay the most?
- Which US states have the most data science opportunities?

## Key Findings
- Director and ML Engineer roles have the highest average salaries ($130K and $126K)
- Analyst roles average $66K, a realistic entry-level target
- California dominates the job market with 150+ postings, followed by Massachusetts and New York

## Project Structure
- `analysis.py` — main analysis script
- `salary_by_title.png` — average salary by job title chart
- `jobs_by_location.png` — top 10 locations by job count chart
- `data_cleaned_2021.csv` — dataset

## How to Run
1. Clone the repo
2. Install dependencies: `pip install pandas matplotlib`
3. Run: `python analysis.py`