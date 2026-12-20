
from pathlib import Path
import pandas as pd

# Locate the project and data directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_datasets():
    """Load all four original CSV datasets."""

    files = {
        "bdms": "bdms.csv",
        "outlets": "outlets.csv",
        "billing": "billing-monthly.csv",
        "visits": "visit-log.csv"
    }

    datasets = {}

    for name, filename in files.items():
        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Missing dataset: {file_path}"
            )

        datasets[name] = pd.read_csv(file_path)

    return datasets


def prepare_datasets(datasets):
    """Standardize dates and basic categorical fields."""

    bdms = datasets["bdms"].copy()
    outlets = datasets["outlets"].copy()
    billing = datasets["billing"].copy()
    visits = datasets["visits"].copy()

    # Parse dates without losing mixed date formats
    bdms["Joined"] = pd.to_datetime(
        bdms["Joined"], format="mixed",
        dayfirst=True, errors="coerce"
    )

    outlets["Onboarded"] = pd.to_datetime(
        outlets["Onboarded"], format="mixed",
        dayfirst=True, errors="coerce"
    )

    billing["Month"] = pd.to_datetime(
        billing["Month"], format="mixed",
        errors="coerce"
    )

    visits["Visit Date"] = pd.to_datetime(
        visits["Visit Date"], format="mixed",
        dayfirst=True, errors="coerce"
    )

    # Standardize status for analysis
    outlets["Status Clean"] = (
        outlets["Status"]
        .fillna("Unknown")
        .str.strip()
        .str.lower()
    )

    # Standardize town text, without assuming territory ownership
    outlets["Town Clean"] = (
        outlets["Town"]
        .str.strip()
        .str.title()
    )

    return {
        "bdms": bdms,
        "outlets": outlets,
        "billing": billing,
        "visits": visits
    }


def dataset_report(datasets):
    """Display basic information about each dataset."""

    for name, df in datasets.items():
        print(f"\n--- {name.upper()} ---")
        print("Rows:", len(df))
        print("Columns:", list(df.columns))
        print("Missing values:")
        print(df.isnull().sum())


if __name__ == "__main__":
    raw_data = load_datasets()
    clean_data = prepare_datasets(raw_data)

    dataset_report(clean_data)

    print("\nAll datasets loaded successfully!")
