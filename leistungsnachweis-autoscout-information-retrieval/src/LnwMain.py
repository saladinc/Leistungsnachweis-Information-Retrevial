from src.config import RAW_DATA_PATH, PROCESSED_DATA_PATH
from src.file_utility import read_csv, write_jsonl, read_jsonl
from src.transform_service import transform_row
from src.solr_index_service import index_documents
from src.solr_search_service import search_cars


def preprocess():
    print("Reading CSV...")
    df = read_csv(RAW_DATA_PATH)

    print("Converting to records...")
    records = df.to_dict(orient="records")

    print("Transforming rows...")
    clean_records = []

    for i, row in enumerate(records, start=1):
        clean_records.append(transform_row(row))
        if i % 500 == 0:
            print(f"{i} rows transformed...")

    print("Writing JSONL...")
    write_jsonl(clean_records, PROCESSED_DATA_PATH)

    print(f"{len(clean_records)} cleaned records written to {PROCESSED_DATA_PATH}")


def index_data():
    documents = read_jsonl(PROCESSED_DATA_PATH)
    index_documents(documents)


def demo_search():
    search_cars("bmw automatik")
    search_cars("porsche leder")
    search_cars("diesel kombi")


if __name__ == "__main__":
    print("Leistungsnachweis")
    #preprocess()
    #index_data()
    #demo_search()