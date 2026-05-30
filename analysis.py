import pandas as pd

# Load the dataset
df = pd.read_csv("data_cleaned_2021.csv")

# First look at the data
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())

# Clean the data
df = df.dropna()
df = df.drop_duplicates()
df.columns = df.columns.str.strip()

print("\nShape after cleaning:", df.shape)

import sqlite3

# Load data into SQLite database
conn = sqlite3.connect("jobs.db")
df.to_sql("jobs", conn, if_exists="replace", index=False)

# Query 1: Average salary by job title
query1 = """
SELECT job_title_sim, ROUND(AVG("Avg Salary(K)"), 1) as avg_salary
FROM jobs
GROUP BY job_title_sim
ORDER BY avg_salary DESC
"""

result1 = pd.read_sql(query1, conn)
print("\nAverage Salary by Job Title:")
print(result1)

import matplotlib.pyplot as plt

# Remove the 'na' row
result1_clean = result1[result1["job_title_sim"] != "na"]

# Create the chart
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(result1_clean["job_title_sim"], result1_clean["avg_salary"], color="steelblue")

# Labels and title
ax.set_xlabel("Average Salary (K USD)")
ax.set_title("Average Salary by Job Title in Data Science (US, 2021)")
ax.invert_yaxis()

plt.tight_layout()
plt.savefig("salary_by_title.png")
print("\nChart saved as salary_by_title.png")

# Query 2: Top 10 locations by number of jobs
query2 = """
SELECT "Job Location", COUNT(*) as job_count
FROM jobs
GROUP BY "Job Location"
ORDER BY job_count DESC
LIMIT 10
"""

result2 = pd.read_sql(query2, conn)
print("\nTop 10 Locations by Job Count:")
print(result2)

# Chart 2
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(result2["Job Location"], result2["job_count"], color="coral")
ax.set_xlabel("Number of Jobs")
ax.set_title("Top 10 US Locations for Data Science Jobs (2021)")
ax.invert_yaxis()

plt.tight_layout()
plt.savefig("jobs_by_location.png")
print("Chart saved as jobs_by_location.png")