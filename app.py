import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
import plotly.express as px
import os

# Folder create for report files
output_folder = "Netflix_Report_Files"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Load dataset
df = pd.read_csv('netflix1.csv')

# Clean column names
df.columns = df.columns.str.strip()

# Basic info
print(df.columns)
print(df.head(4))
print(df.info())
print(df.isna().sum())
print(df.duplicated().sum())

# Drop column
df.drop(columns="show_id", inplace=True, errors='ignore')

# Release year stats
print(df[['release_year']].describe())

# =========================
# Plot 1 Movies vs TV Shows
# =========================
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='type')
plt.title('Count of Movies vs TV Shows')
plt.savefig(output_folder + "/1_Movies_vs_TVShows.png")
plt.close()

# =========================
# Plot 2 Content Over Time
# =========================
df['date_added'] = pd.to_datetime(df['date_added'])
df['year_added'] = df['date_added'].dt.year

content_per_year = df.groupby(['year_added', 'type']).size().unstack().fillna(0)

content_per_year.plot(kind='line', figsize=(12,6), marker='o')
plt.title('Movies and TV Shows Added Each Year')
plt.xlabel('Year')
plt.ylabel('Count')
plt.grid(True)
plt.savefig(output_folder + "/2_Content_Over_Time.png")
plt.close()

# =========================
# Plot 3 Top Genres
# =========================
genres = df['listed_in'].str.split(', ', expand=True).stack()
top_genres = genres.value_counts().head(10)

plt.figure(figsize=(8,5))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title('Top 10 Genres on Netflix')
plt.savefig(output_folder + "/3_Top_Genres.png")
plt.close()

# =========================
# Plot 4 Runtime Distribution
# =========================
df['duration'] = df['duration'].str.replace(' min','')
df['duration'] = pd.to_numeric(df['duration'], errors='coerce')

plt.figure(figsize=(8,5))
sns.histplot(df['duration'], bins=30)
plt.title('Runtime Distribution')
plt.savefig(output_folder + "/4_Runtime_Distribution.png")
plt.close()

# =========================
# Plot 5 Top Release Years
# =========================
top_years = df['release_year'].value_counts().head(10)

plt.figure(figsize=(8,5))
sns.barplot(x=top_years.index, y=top_years.values)
plt.title('Top 10 Release Years')
plt.savefig(output_folder + "/5_Top_Release_Years.png")
plt.close()

# =========================
# Summary CSV
# =========================
summary = {
    "Total Movies": df[df['type']=='Movie'].shape[0],
    "Total TV Shows": df[df['type']=='TV Show'].shape[0],
    "Top Genre": top_genres.index[0],
    "Most Content Year": df['release_year'].mode()[0]
}

summary_df = pd.DataFrame(summary.items(), columns=['Metric','Value'])
summary_df.to_csv(output_folder + '/Netflix_EDA_Summary.csv', index=False)

# =========================
# Internship Report Text
# =========================
report_text = """
Netflix Dataset EDA Project

This project analyzes the Netflix dataset to explore content distribution,
trends over time, genres, and runtime distribution.

Key Analysis Performed:
1. Count of Movies vs TV Shows
2. Content growth over time
3. Top 10 genres on Netflix
4. Runtime distribution of content
5. Top 10 release years
6. Summary statistics exported

Conclusion:
Movies are more common than TV Shows on Netflix.
Content addition increased significantly after 2015.
Drama and International content are among the most common genres.
Most movies have runtime between 80 to 120 minutes.
"""

with open(output_folder + "/Project_Report.txt", "w") as f:
    f.write(report_text)

print("All files saved in folder:", output_folder)