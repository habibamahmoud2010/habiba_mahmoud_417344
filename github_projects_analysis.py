import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load the prepared CSV file
df = pd.read_csv("github_projects.csv")

# Create SQLite database and import data into Repositories
conn = sqlite3.connect("github_projects.db")
df.to_sql("Repositories", conn, if_exists="replace", index=False)

# 1. Repositories with more than 10,000 stars
q1 = """
SELECT name, full_name, stargazers_count
FROM Repositories
WHERE stargazers_count > 10000
ORDER BY stargazers_count DESC;
"""
print("Repositories with more than 10,000 stars")
print(pd.read_sql_query(q1, conn))

# 2. Repository names containing "Machine"
q2 = """
SELECT name, full_name, stargazers_count
FROM Repositories
WHERE name LIKE '%Machine%'
ORDER BY stargazers_count DESC;
"""
print("\nRepositories whose names contain 'Machine'")
print(pd.read_sql_query(q2, conn))

# 3. AND
q3 = """
SELECT name, language, stargazers_count
FROM Repositories
WHERE stargazers_count > 10000 AND language = 'Python'
ORDER BY stargazers_count DESC;
"""
print("\nAND query")
print(pd.read_sql_query(q3, conn))

# 4. OR
q4 = """
SELECT name, language, stargazers_count
FROM Repositories
WHERE language = 'Python' OR language = 'C++'
ORDER BY stargazers_count DESC;
"""
print("\nOR query")
print(pd.read_sql_query(q4, conn))

# 5. NOT
q5 = """
SELECT name, archived, stargazers_count
FROM Repositories
WHERE NOT archived
ORDER BY stargazers_count DESC;
"""
print("\nNOT query")
print(pd.read_sql_query(q5, conn))

# 6. Top 10 repositories
q6 = """
SELECT name, full_name, stargazers_count, language
FROM Repositories
ORDER BY stargazers_count DESC
LIMIT 10;
"""
top10 = pd.read_sql_query(q6, conn)
print("\nTop 10 repositories")
print(top10)

# 7. Summary statistics
q7 = """
SELECT COUNT(*) AS total_repositories,
       ROUND(AVG(stargazers_count), 2) AS average_stars
FROM Repositories;
"""
print("\nSummary statistics")
print(pd.read_sql_query(q7, conn))

# 8. Languages with more than 5 repositories
q8 = """
SELECT COALESCE(language, 'Unknown') AS language,
       COUNT(*) AS repository_count
FROM Repositories
GROUP BY language
HAVING COUNT(*) > 5
ORDER BY repository_count DESC;
"""
print("\nLanguages with more than 5 repositories")
print(pd.read_sql_query(q8, conn))

# 9. Creation trends
q9 = """
SELECT substr(created_at, 1, 4) AS year,
       COUNT(*) AS repository_count
FROM Repositories
GROUP BY year
ORDER BY year;
"""
trend = pd.read_sql_query(q9, conn)

# Visualization 1
plot_data = top10.sort_values("stargazers_count")
plt.figure(figsize=(10, 6))
plt.barh(plot_data["name"], plot_data["stargazers_count"])
plt.xlabel("Number of Stars")
plt.ylabel("Repository")
plt.title("Top 10 GitHub Repositories by Stars")
plt.tight_layout()
plt.show()

# Visualization 2
plt.figure(figsize=(10, 5))
plt.plot(trend["year"], trend["repository_count"], marker="o")
plt.xlabel("Creation Year")
plt.ylabel("Number of Repositories")
plt.title("Repository Creation Trends Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

conn.close()
