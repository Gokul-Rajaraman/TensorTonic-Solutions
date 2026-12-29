import math


def retrieve_top_k(query_embedding, chunks, k):
    """
    Returns: ranked copies of the k most similar chunk records with scores
    """
    #pass
    cos_similarities=[]
    def cos(a,b):
        if len(a)!=len(b):
            return float("inf")
        num=0
        den_1=0
        den_2=0
        for i in range(len(a)):
            num+=a[i]*b[i]
            den_1+=a[i]**2
            den_2+=b[i]**2
        if den_1!=0 and den_2!=0:
            return num/math.sqrt(den_1*den_2)
        else:
            return 0
    for i in range(len(chunks)):
        emb=chunks[i]["embedding"]
        cos_similarity=cos(query_embedding,emb)
        cos_similarities.append([cos_similarity,-i])
    cos_similarities.sort(reverse=True)
    res=[]
    for i in range(k):
        chunk=chunks[-cos_similarities[i][1]].copy()
        chunk["score"]=cos_similarities[i][0]
        res.append(chunk)
    return res
    