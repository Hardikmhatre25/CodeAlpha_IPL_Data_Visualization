import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# IPL Cricket Data Visualization
# Run from the project root: python ipl_visualization.py

DATA_FILE = os.path.join("dataset", "matches.csv")
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(
        f"Could not find {DATA_FILE}. Put your matches.csv inside the dataset folder."
    )

df = pd.read_csv(DATA_FILE)
required = ["season", "winner", "toss_decision", "venue", "player_of_match"]
missing = [col for col in required if col not in df.columns]
if missing:
    raise ValueError(
        "Your CSV is missing these columns: " + ", ".join(missing) +
        ". Use an IPL matches dataset with these column names."
    )

# Basic cleaning
for col in ["winner", "toss_decision", "venue", "player_of_match"]:
    df[col] = df[col].fillna("Unknown").astype(str).str.strip()
df["season"] = pd.to_numeric(df["season"], errors="coerce")
df = df.dropna(subset=["season"])
df["season"] = df["season"].astype(int)

sns.set_theme(style="whitegrid")

def save_chart(filename):
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename), dpi=200, bbox_inches="tight")
    plt.show()
    plt.close()

print("Dataset loaded successfully!")
print(f"Rows: {len(df)}")
print(df.head())

# 1. Matches per season
plt.figure(figsize=(10, 5))
season_counts = df["season"].value_counts().sort_index()
sns.barplot(x=season_counts.index.astype(str), y=season_counts.values)
plt.title("IPL Matches by Season")
plt.xlabel("Season")
plt.ylabel("Number of matches")
plt.xticks(rotation=45)
save_chart("matches_by_season.png")

# 2. Teams with most wins
plt.figure(figsize=(10, 6))
wins = df["winner"].replace("Unknown", pd.NA).dropna().value_counts().head(10)
sns.barplot(x=wins.values, y=wins.index)
plt.title("Top 10 IPL Teams by Match Wins")
plt.xlabel("Number of wins")
plt.ylabel("Team")
save_chart("top_teams_by_wins.png")

# 3. Toss decision split
plt.figure(figsize=(7, 7))
toss_counts = df["toss_decision"].value_counts()
plt.pie(toss_counts.values, labels=toss_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Toss Decision Analysis")
save_chart("toss_decisions.png")

# 4. Players with most Player of the Match awards
plt.figure(figsize=(10, 6))
player_counts = df["player_of_match"].replace("Unknown", pd.NA).dropna().value_counts().head(10)
sns.barplot(x=player_counts.values, y=player_counts.index)
plt.title("Top 10 Player of the Match Award Winners")
plt.xlabel("Awards")
plt.ylabel("Player")
save_chart("top_players.png")

# 5. Most-used venues
plt.figure(figsize=(10, 6))
venue_counts = df["venue"].replace("Unknown", pd.NA).dropna().value_counts().head(10)
sns.barplot(x=venue_counts.values, y=venue_counts.index)
plt.title("Top 10 IPL Match Venues")
plt.xlabel("Number of matches")
plt.ylabel("Venue")
save_chart("top_venues.png")

# 6. Season trend line
plt.figure(figsize=(10, 5))
sns.lineplot(x=season_counts.index, y=season_counts.values, marker="o")
plt.title("IPL Matches: Season-wise Trend")
plt.xlabel("Season")
plt.ylabel("Number of matches")
save_chart("season_trend.png")

print(f"\nDone! Charts have been saved in the '{OUTPUT_DIR}' folder.")
