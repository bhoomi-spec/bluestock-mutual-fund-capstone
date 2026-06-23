import pandas as pd
import requests

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

history = pd.DataFrame(
    data["data"]
)

history.to_csv(
    "data/raw/hdfc_top100_live.csv",
    index=False
)

print(
    "Saved:",
    history.shape
)