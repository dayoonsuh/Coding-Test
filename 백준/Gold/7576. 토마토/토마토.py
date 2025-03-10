from collections import deque

dy = [-1, 1, 0, 0]
dx = [0, 0, -1, 1]

def oob(x, y):
    return y < 0 or x < 0 or x >= n or y >= m

m, n = map(int, input().split())
g = []
for _ in range(n):
    g.append(list(map(int, input().split())))

queue = deque([])
for i in range(n):
    for j in range(m):
        if g[i][j] == 1:
            queue.append((i, j))
def bfs():
    while queue:
        x, y = queue.popleft()
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            if not oob(nx, ny)  and g[nx][ny] == 0:
                g[nx][ny] = g[x][y] + 1
                queue.append((nx, ny))
bfs()

day = 0
for r in range(n):
    for c in range(m):
        cur = g[r][c]
        if cur == 0:
            print(-1)
            exit()
        day = max(day, cur)

print(day - 1)
