from collections import deque

def solution(begin, target, words):

    n = len(words)
    m = len(begin)
    
    q = deque()
    d = {word: [] for word in words}

    for i in range(n):
        a = words[i]
        for j in range(n):
            b = words[j]
            if a == b:
                continue

            diff = 0
            for k in range(m):
                if a[k] != b[k]:
                    diff += 1
                    if diff > 1:
                        break
            if diff == 1:
                d[a].append(b)
    # print(d)
    for j in range(n):
        b = words[j]
        diff = 0
        for k in range(m):
            if begin[k] != b[k]:
                diff += 1
                if diff > 1:
                    break
        if diff == 1:
            q.append((b, 1))
    # print(q)

    visited = set()
    while len(q) > 0:
        print(q)
        w, c = q.popleft()
        

        if w == target:
            return c
        
        for ww in d[w]:
            if ww not in visited:
                q.append((ww, c+1))
                visited.add(ww)

    return 0