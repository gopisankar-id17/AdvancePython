import pandas as pd
import json

# Convert CSV to JSON
df = pd.read_csv("netflix_titles.csv")
df.to_json("netflix_titles.json", orient="records", indent=4)

print("CSV → JSON conversion done!\n")

# Print first 3 items
with open("netflix_titles.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("First 3 items:")
for item in data[:3]:
    print(item)
