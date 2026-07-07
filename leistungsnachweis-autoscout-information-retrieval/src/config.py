from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = BASE_DIR / "src" / "raw" / "autoscout24_dataset_20251108.csv"
PROCESSED_DATA_PATH = BASE_DIR / "src" / "processed" / "autoscout_clean.jsonl"

SOLR_URL = "http://localhost:8983/solr/autoscout-core"
BATCH_SIZE = 500