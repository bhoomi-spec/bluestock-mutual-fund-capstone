"""
====================================================
Fetch Latest NAV Data from MFAPI
====================================================
"""

from pathlib import Path

import requests

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

OUTPUT = ROOT / "data" / "raw"

OUTPUT.mkdir(exist_ok=True)

URL = "https://api.mfapi.in/mf"

fund_master = pd.read_csv(

    ROOT / "data" / "processed" / "01_fund_master_clean.csv"

)

records = []

print("Downloading latest NAV data...")

for amfi in fund_master["amfi_code"]:

    try:

        response = requests.get(

            f"{URL}/{amfi}",

            timeout=10

        )

        if response.status_code != 200:

            continue

        data = response.json()

        latest = data["data"][0]

        records.append({

            "amfi_code": amfi,

            "date": latest["date"],

            "nav": latest["nav"]

        })

    except Exception:

        continue

latest_nav = pd.DataFrame(records)

latest_nav.to_csv(

    OUTPUT / "latest_nav.csv",

    index=False

)

print()

print("Downloaded", len(latest_nav), "funds.")

print()

print("Saved to")

print(

    OUTPUT / "latest_nav.csv"

)