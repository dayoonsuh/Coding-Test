from collections import deque

dx = [-1, 1, 0, 0]
dy = [0, 0, 1, -1]

def oob(x, y):
    if x < 0 or y < 0 or x >= n or y >= m:
        return True

n, m = map(int, input().split())
g = deque([])
for i in range(n):
    g.append((list(input())))

queue = deque([])
visited = set()
start = (0, 0)

for i in range(n):
    for j in range(m):
        if g[i][j] == 'S':
            start = (i, j)
        elif g[i][j] == '*':
            visited.add((i, j))
            queue.append((i, j, 'w', 0))
visited.add(start)
queue.append((start[0], start[1], 'dudu', 0))

while queue:
    x, y, what, dist = queue.popleft()

    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]

        if oob(nx, ny):
            continue

        if (nx, ny) not in visited:

            if g[nx][ny] == 'X':
                continue

            if what == 'dudu':
                if g[nx][ny] == 'D':
                    print(dist + 1)
                    exit()
                elif g[nx][ny] == '.':
                    g[nx][ny] = 'dudu'
                    queue.append((nx, ny, 'dudu', dist + 1))
                    visited.add((nx, ny))

            elif what == 'w':
                if g[nx][ny] == 'D':
                    continue
                elif g[nx][ny] == '.':
                    g[nx][ny] = 'w'
                    queue.append((nx, ny, 'w', 0))
                    visited.add((nx, ny))

print("KAKTUS")