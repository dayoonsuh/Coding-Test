def bfs(i, j):
    queue = [(i,j)]
    while queue:
        x, y = queue.pop(0)
        
        if visited[x][y]:
            continue

        visited[x][y] = True
        for dx, dy, in [(0, 1), (1, 0), (-1, 0), (0,-1), (1,1), (-1,1), (1,-1), (-1,-1)]:
            nx, ny = x+dx, y + dy
            if 0<=nx<m and 0<=ny<n and graph[nx][ny] == 1:
                queue.append((nx, ny))

m, n = map(int, input().split())
graph = []
for i in range(m):
    graph.append(list(map(int, input().split())))

visited = [[False for _ in range(n)] for _ in range (m)]

cnt = 0

for i in range(m):
    for j in range(n):
        if graph[i][j] == 1 and not visited[i][j]:

            bfs(i, j)
            cnt += 1

print(cnt)