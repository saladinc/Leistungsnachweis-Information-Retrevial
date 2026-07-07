def recall(docs_ret, rel_docs):
    if not rel_docs:
        return 0.0
    return len(set(docs_ret).intersection(rel_docs)) / len(rel_docs)

def precision(docs_ret, rel_docs):
    if not docs_ret:
        return 0.0
    return len(set(docs_ret).intersection(rel_docs)) / len(docs_ret)

def f_score(recall_val, precision_val):
    if precision_val + recall_val == 0:
        return 0.0
    return 2 * (precision_val * recall_val) / (precision_val + recall_val)

def average_precision(retrieved_ids, relevant_ids):
    if not relevant_ids:
        return 0.0

    hit_count = 0
    precision_values = []

    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            hit_count += 1
            precision_values.append(hit_count / rank)

    if not precision_values:
        return 0.0

    return sum(precision_values) / len(relevant_ids)