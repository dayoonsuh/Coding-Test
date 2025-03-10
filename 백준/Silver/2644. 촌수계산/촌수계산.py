from collections import deque

n = int(input())
start, end = map(int, input().split())
m = int(input())
g = {i: [] for i in range(1, n+1)}
for i in range(m):
    p, c = map(int,input().split())
    g[p].append(c)
    g[c].append(p)

queue = deque([(start, 0)])
visited = {start}
answer = -1
while queue:
    who, dist = queue.popleft()
    if who == end:
        answer = dist
        break
    for child in g[who]:
        if child not in visited:
            queue.append((child, dist+1))
            visited.add(child)
print(answer)