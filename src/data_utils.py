import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame."""
    return pd.read_csv(path)


def preview_data(df: pd.DataFrame, rows: int = 5) -> pd.DataFrame:
    """Return the first rows of a DataFrame."""
    return df.head(rows)
