import pandas as pd

# -------------------------------
# 1. LOAD DATA (Fix warning)
# -------------------------------
df = pd.read_csv("IPL.csv", low_memory=False)

print("Dataset Loaded Successfully!\n")

# -------------------------------
# 2. CHECK COLUMN NAMES (IMPORTANT)
# -------------------------------
print("Available Columns:")
print(df.columns, "\n")

# -------------------------------
# 3. HEAD (First Rows)
# -------------------------------
print("First 5 Rows:")
print(df.head(), "\n")

# -------------------------------
# 4. TAIL (Last Rows)
# -------------------------------
print("Last 5 Rows:")
print(df.tail(), "\n")

# -------------------------------
# 5. DESCRIBE (Statistics)
# -------------------------------
print("Statistical Summary:")
print(df.describe(), "\n")

# -------------------------------
# 6. FILTERING (Corrected Columns)
# -------------------------------

# Example 1: Filter by batting team (Mumbai Indians)
if 'batting_team' in df.columns:
    print("Filter: batting_team = Mumbai Indians")
    mi_matches = df[df['batting_team'] == 'Mumbai Indians']
    print(mi_matches.head(), "\n")
else:
    print("Column 'batting_team' not found\n")


# Example 2: Filter by season (if available)
if 'season' in df.columns:
    print("Filter: season = 2019")
    season_2019 = df[df['season'] == 2019]
    print(season_2019.head(), "\n")
else:
    print("Column 'season' not found\n")


# Example 3: Multiple conditions
if 'batting_team' in df.columns and 'season' in df.columns:
    print("Filter: Mumbai Indians AND season 2019")
    combined = df[
        (df['batting_team'] == 'Mumbai Indians') &
        (df['season'] == 2019)
    ]
    print(combined.head(), "\n")

    # -------------------------------
    # 7. SAVE OUTPUT
    # -------------------------------
    combined.to_csv("filtered_output.csv", index=False)
    print("Filtered data saved as filtered_output.csv")

else:
    print("Required columns not found for combined filtering\n")


# -------------------------------
# 8. ANALYSIS 
# -------------------------------

# Top 5 batting teams (most appearances)
if 'batting_team' in df.columns:
    print("\n🔹 Top 5 Batting Teams:")
    print(df['batting_team'].value_counts().head())

# Top 5 batsmen (most runs)
if 'batter_runs' in df.columns and 'batter' in df.columns:
    print("\n🔹 Top 5 Batsmen by Total Runs:")
    print(df.groupby('batter')['batter_runs'].sum().sort_values(ascending=False).head())