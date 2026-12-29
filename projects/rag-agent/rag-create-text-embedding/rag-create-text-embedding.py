import math

def create_chunk_embeddings(chunks, token_embeddings, attention_masks):
    #pass
    p=[]
    for i in range(len(token_embeddings)):
        embedding=token_embeddings[i]
        mask=attention_masks[i]
        p_i=[0]*len(embedding[0])
        for j in range(len(embedding)):
            m=mask[j]
            for k in range(len(embedding[j])):
                p_i[k]+=m*embedding[j][k]
        den=sum(mask)
        if den!=0:
            for k in range(len(p_i)):
                p_i[k]=p_i[k]/den
        p.append(p_i)
    res=[]
    for p_i in p:
        s=0
        for ele in p_i:
            s+=ele*ele
        if s!=0:
            e_i=[]
            for ele in p_i:
                e_i.append(ele/math.sqrt(s))
            res.append(e_i)
        else:
            res.append([0]*len(p_i))
    chunks_new=[]
    for i in range(len(chunks)):
        chunks_new.append(chunks[i].copy())
    for i in range(len(chunks_new)):
        chunks_new[i]["embedding"]=res[i]
    return chunks_new