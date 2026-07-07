import pysolr
from src.config import SOLR_URL, BATCH_SIZE


def get_solr():
    return pysolr.Solr(SOLR_URL, always_commit=False, timeout=30)


def index_documents(documents: list[dict]) -> None:
    solr = get_solr()
    print(f"Going to index {len(documents)} documents")

    for i in range(0, len(documents), BATCH_SIZE):
        batch = documents[i:i + BATCH_SIZE]
        solr.add(batch)

    solr.commit()
    print("Documents indexed successfully")