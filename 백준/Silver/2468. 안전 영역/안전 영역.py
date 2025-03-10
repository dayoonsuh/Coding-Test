from collections import deque


def oob(x, y):
    if x < 0 or y < 0 or x >= n or y >= n:
        return True


def bfs(r, c):
    queue = deque([(r, c)])
    while queue:
        x, y = queue.popleft()

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]

            if oob(nx, ny):
                continue

            if is_safe[nx][ny] and (nx, ny) not in visited:
                queue.append((nx, ny))
                visited.add((nx, ny))


dx = [-1, 1, 0, 0]
dy = [0, 0, 1, -1]
n = int(input())
g = deque([])
max_val = 0
answer = 0
for _ in range(n):
    line = list(map(int, input().split()))
    g.append(line)
    max_val = max(max_val, max(line))

ans_list = deque([])
for t in range(0, max_val):
    is_safe = [[True for _ in range(n)] for _ in range(n)]
    safe_list = deque([])

    for r in range(n):
        for c in range(n):
            if g[r][c] <= t:
                is_safe[r][c] = False
            else:
                safe_list.append((r, c))

    visited = set()
    cnt = 0
    for r, c in safe_list:
        if (r, c) not in visited:
            bfs(r, c)
            cnt += 1

    if cnt > answer:
        answer = cnt

print(answer)
