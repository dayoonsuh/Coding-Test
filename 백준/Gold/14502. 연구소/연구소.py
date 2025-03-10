from collections import deque
import copy
dx = [0, 0, 1, -1]
dy = [1, -1, 0, 0]
def oob(x, y):
    if x < 0 or y < 0 or x >= n or y >= m:
        return True

def spread_virus():
    copied = copy.deepcopy(g)
    queue = deque([])
    visited = set()
    for i in range(n):
        for j in range(m):
            if copied[i][j] == 2 and (i, j) not in visited:
                queue.append((i, j))
                visited.add((i, j))
                while queue:
                    x, y = queue.popleft()
                    for d in range(4):
                        nx = x + dx[d]
                        ny = y + dy[d]
                        if oob(nx, ny) or (nx, ny) in visited or copied[nx][ny] != 0:
                            continue
                        copied[nx][ny] = 2
                        queue.append((nx, ny))
                        visited.add((nx,ny))
    temp = 0
    global answer
    for a in range(n):
        for b in range(m):
            if copied[a][b] == 0:
                temp += 1
    if temp > answer:
        answer = temp

def make_wall(count):
    if count == 3:
        spread_virus()
        return
    else:
        for i in range(n):
            for j in range(m):
                if g[i][j] == 0:
                    g[i][j] = 1
                    make_wall(count + 1)
                    g[i][j] = 0


n, m = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(n)]
answer = 0
make_wall(0)
print(answer)
