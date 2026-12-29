import re

ABSTENTION_ANSWER = "I don't know based on the provided context."
CITATION_PATTERN = r"\[([A-Za-z0-9][A-Za-z0-9_-]*)\]"


def validate_citations(answer, retrieved_ids):
    #pass
    citations=[]
    # for i in range(len(answer)):
    #     if answer[i]=="[":
    #         j=i
    #         while j<=len(answer) and answer[j]!="]":
    #             j+=1
    #         if answer[i+1:j] not in citations:
    #             citations.append(answer[i+1:j])
    citations=re.findall(r"\[([a-zA-Z0-9][\w-]*)\]",answer)
    cite=[]
    for i in citations:
        if i not in cite:
            cite.append(i)
    citations=cite
    print(citations)
    if answer=="" or citations==[]:
        return {"answer":"I don't know based on the provided context.","citations":[]}
    for cite in citations:
        if cite not in retrieved_ids:
            return {"answer":"I don't know based on the provided context.","citations":[]}
    return {"answer":answer.strip(),"citations":citations}