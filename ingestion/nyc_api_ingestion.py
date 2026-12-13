import requests
import pandas as pd
from pathlib import Path

API_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$limit": 1000,
    "$order": "created_date DESC"
}

response = requests.get(API_URL,
                       params=params,
                       timeout=60
                       )


response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

output_path = Path("data/raw/nyc_311_raw.parquet")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_parquet(output_path, index=False)

print("Records downloaded:", len(df))
print("Clumns:", df.columns.tolist())
print("Saved to:", output_path)
print(df.head())
