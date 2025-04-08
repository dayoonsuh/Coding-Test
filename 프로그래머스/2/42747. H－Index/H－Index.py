def solution(citations):
    n = len(citations)
    citations = sorted(citations)

    h_index = n
    for i in range(n):
        if citations[i] < h_index:
            h_index -= 1

    return h_index