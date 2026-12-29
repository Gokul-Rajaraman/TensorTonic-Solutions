def build_context(retrieved_chunks, max_words):
    """
    Returns: labeled context containing the longest ranked prefix that fits
    """
    #pass
    i=0
    cumulative_words=0
    output=""
    for i in range(len(retrieved_chunks)):
        chunk=retrieved_chunks[i]
        L=chunk["text"].split()
        if len(L)+cumulative_words>max_words:
            break
        cumulative_words+=len(L)
        if output=="":
            output+="["+chunk["id"]+"]"+"\n"+chunk["text"]+"\n"
        else:
            output+="\n"+"["+chunk["id"]+"]"+"\n"+chunk["text"]+"\n"
    return output[:-1]
        
        