"""
===========================================================
Bluestock Mutual Fund Recommendation Engine
===========================================================
"""

from pathlib import Path

import pandas as pd

# ---------------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data" / "processed"

performance = pd.read_csv(

    DATA / "07_scheme_performance_clean.csv"

)

# ---------------------------------------------------------
# Risk Mapping
# ---------------------------------------------------------

RISK_MAP = {

    "LOW": [

        "Low",

        "Very Low"

    ],

    "MODERATE": [

        "Moderate"

    ],

    "HIGH": [

        "Moderately High",

        "High",

        "Very High"

    ]

}

# ---------------------------------------------------------

print()

print("="*60)

print(" Bluestock Mutual Fund Recommendation Engine ")

print("="*60)

print()

risk = input(

    "Risk Appetite (Low / Moderate / High): "

).strip().upper()

if risk not in RISK_MAP:

    print()

    print("Invalid Risk Category.")

    exit()

# ---------------------------------------------------------

recommended = (

    performance[

        performance["risk_grade"]

        .isin(

            RISK_MAP[risk]

        )

    ]

    .sort_values(

        [

            "sharpe_ratio",

            "return_3yr_pct"

        ],

        ascending=False

    )

    .head(3)

)

print()

print("="*60)

print(" TOP RECOMMENDATIONS ")

print("="*60)

print()

print(

    recommended[[

        "scheme_name",

        "fund_house",

        "category",

        "risk_grade",

        "return_3yr_pct",

        "sharpe_ratio",

        "expense_ratio_pct"

    ]]

)

print()

print("="*60)