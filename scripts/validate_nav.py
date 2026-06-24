import pandas as pd

nav = pd.read_csv(
    "data/processed/clean_nav.csv"
)

print("Rows:", len(nav))

print(
    "\nMissing NAV values:",
    nav["nav"].isna().sum()
)

print(
    "\nNAV <= 0:",
    (nav["nav"] <= 0).sum()
)

print(
    "\nDuplicate rows:",
    nav.duplicated().sum()
)

print(
    "\nMissing Dates:",
    nav["date"].isna().sum()
)