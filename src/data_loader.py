from pathlib import Path
import pandas as pd

RAW_DATA = Path("data/raw")


def load_dataset():
    return pd.read_excel(RAW_DATA / "ethiopia_fi_unified_data.xlsx", sheet_name="ethiopia_fi_unified_data")


def load_reference_codes():
    return pd.read_excel(RAW_DATA / "reference_codes.xlsx", sheet_name="reference_codes")