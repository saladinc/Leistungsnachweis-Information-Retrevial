import json
import pandas as pd


def read_csv(file_path, nrows=None) -> pd.DataFrame:
    return pd.read_csv(
        file_path,
        nrows=nrows,
        engine="python",
        encoding="utf-8",
        on_bad_lines="warn"
    )


def write_jsonl(records: list[dict], file_path) -> None:
    with open(file_path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_jsonl(file_path) -> list[dict]:
    records = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
    return records