from pathlib import Path
import pandas as pd

data_dir = Path(__file__).resolve().parent.parent / "data"
csv_files = list(data_dir.glob("*.csv"))
if not csv_files:
    raise FileNotFoundError(f"No CSV found in {data_dir}")

df = pd.read_csv(csv_files[0], encoding="latin1")
print("Using file:", csv_files[0].name)
print("Shape:", df.shape)
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())
print("\nSummary Statistics:\n", df.describe())
