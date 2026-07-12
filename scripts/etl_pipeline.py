import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def run_script(script_name):
    script_path = BASE_DIR / script_name

    print("\n" + "=" * 60)
    print(f"Running {script_name}...")
    print("=" * 60)

    result = subprocess.run(
        [sys.executable, str(script_path)]
    )

    if result.returncode != 0:
        print(f"\nERROR: {script_name} failed.")
        sys.exit(1)

    print(f"{script_name} completed successfully.")


def main():

    print("\nBLUESTOCK ETL PIPELINE")
    print("=" * 60)

    run_script("data_ingestion.py")
    run_script("data_cleaning.py")
    run_script("create_database.py")

    print("\n" + "=" * 60)
    print("ETL PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    main()