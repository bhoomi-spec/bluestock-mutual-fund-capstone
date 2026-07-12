"""
====================================================
Update NAV History Database
====================================================
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

RAW = ROOT / "data" / "raw"

PROCESSED = ROOT / "data" / "processed"

latest = pd.read_csv(

    RAW / "latest_nav.csv"

)

history = pd.read_csv(

    PROCESSED / "02_nav_history_clean.csv"

)

history["date"] = pd.to_datetime(history["date"])

latest["date"] = pd.to_datetime(latest["date"])

history = pd.concat(

    [

        history,

        latest

    ],

    ignore_index=True

)

history = history.drop_duplicates(

    subset=[

        "amfi_code",

        "date"

    ],

    keep="last"

)

history = history.sort_values(

    [

        "amfi_code",

        "date"

    ]

)

history.to_csv(

    PROCESSED / "02_nav_history_clean.csv",

    index=False

)

print()

print("="*60)

print("NAV Database Updated Successfully")

print("="*60)

print()

print("Records:", len(history))