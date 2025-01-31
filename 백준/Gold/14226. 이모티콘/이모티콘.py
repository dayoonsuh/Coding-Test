from collections import deque

s = int(input())

g = [[-1 for _ in range(s+1)] for _ in range(s+1)]

queue = deque()
queue.append((1, 0))
g[1][0] = 0
while queue:
    em, c = queue.popleft()

    if em == s:
        print(g[em][c])
        break
    #copy
    if 0 <= em <= s and g[em][em] == -1:
        g[em][em] = g[em][c] + 1
        queue.append((em, em))

    if 0 <= em + c <= s and 0 <= c <= s and g[em + c][c] == -1:
        g[em + c][c] = g[em][c] + 1
        queue.append((em + c, c))

    if 0 <= em - 1 <= s and 0 <= c <= s and g[em - 1][c] == -1:
        g[em - 1][c] = g[em][c] + 1
        queue.append((em - 1, c))
