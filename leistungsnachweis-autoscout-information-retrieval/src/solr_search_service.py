import pysolr
from src.config import SOLR_URL


def get_solr():
    return pysolr.Solr(SOLR_URL, timeout=30)


def search_cars(query: str, rows: int = 10, language: str = "all", variant: str = "reduced"):#full vs. reduced
    solr = get_solr()
    solr_query = query

    if variant == "full":
        qf = "description equipment make model fuel transmission body_type"
    elif variant == "reduced":
        qf = "description make model"
    else:
        qf = "description equipment make model fuel transmission body_type"

    params = {
        "rows": rows,
        "defType": "edismax",
        "qf": qf,
        "mm": "100%",
    }

    if language and language != "all":
        params["fq"] = f"language:{language}"

    results = solr.search(solr_query, **params)

    print(f"{len(results)} total matching documents")
    for result in results:
        print(
            result.get("id", ""),
            "|",
            result.get("title", ""),
            "|",
            result.get("price", ""),
            "|",
            result.get("mileage", "")
        )

    return results