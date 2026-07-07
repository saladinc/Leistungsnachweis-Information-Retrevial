from src.solr_search_service import search_cars
from src.evaluation_queries import TEST_QUERIES
from src.evaluation_service import recall, precision, f_score, average_precision

def evaluate_variant(name, variant):
    all_results = []

    for test in TEST_QUERIES:
        print("=" * 60)
        print(f"Variant: {name}")
        print(f"Query: {test['query']}")

        results = search_cars(test["query"], rows=10, language=test["language"], variant=variant)
        retrieved_ids = [doc.get("id", "") for doc in results]
        relevant_ids = test["relevant_ids"]

        p = precision(retrieved_ids, relevant_ids)
        r = recall(retrieved_ids, relevant_ids)
        f1 = f_score(r, p)
        ap = average_precision(retrieved_ids, relevant_ids)

        all_results.append({
            "query": test["query"],
            "precision@10": p,
            "recall@10": r,
            "f1@10": f1,
            "ap": ap
        })

    avg_p = sum(r["precision@10"] for r in all_results) / len(all_results)
    avg_r = sum(r["recall@10"] for r in all_results) / len(all_results)
    avg_f1 = sum(r["f1@10"] for r in all_results) / len(all_results)
    map_score = sum(r["ap"] for r in all_results) / len(all_results)

    return {
        "name": name,
        "avg_p": avg_p,
        "avg_r": avg_r,
        "avg_f1": avg_f1,
        "map": map_score
    }

def run():
    full = evaluate_variant("full", "full")
    reduced = evaluate_variant("reduced", "reduced")

    print("\n" + "=" * 60)
    print("COMPARISON")
    print("=" * 60)
    print(f"{full['name']:<10}  P@10={full['avg_p']:.3f}  R@10={full['avg_r']:.3f}  F1={full['avg_f1']:.3f}  MAP={full['map']:.3f}")
    print(f"{reduced['name']:<10}  P@10={reduced['avg_p']:.3f}  R@10={reduced['avg_r']:.3f}  F1={reduced['avg_f1']:.3f}  MAP={reduced['map']:.3f}")

if __name__ == "__main__":
    run()