def recall_at_k(retrieved_ids: list[str], expected_ids: list[str], k: int) -> float:
    """
    Returns the fraction of unique expected ids found in the first k results.
    """
    #pass
    counts=0
    intersection=[]
    r_k=retrieved_ids[:min(len(retrieved_ids),k)]
    r_k=set(r_k)
    for i in r_k:
        if i in expected_ids:
            counts+=1
    return counts/len(set(expected_ids))