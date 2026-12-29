def chunk_document(text, chunk_size, overlap):
    """
    Returns: normalized overlapping text chunks
    """
    #pass
    L=text.split()
    res=[]
    i=0
    while i<len(L):
        end=min(len(L),i+chunk_size)
        candidate=L[i:end]
        s=candidate[0]
        for c in candidate[1:]:
            s=s+" "+c
        res.append(s)
        if end>=len(L):
            break
        i+=chunk_size-overlap
    return res