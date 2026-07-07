from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "raw" / "autoscout24_dataset_20251108.csv"

def main():
    df = pd.read_csv(CSV_PATH)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 2000)
    pd.set_option("display.max_colwidth", 50)

    print(df.head(20).to_string())

if __name__ == "__main__":
    main()