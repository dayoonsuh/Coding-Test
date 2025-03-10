from collections import deque

dx = [0, 0,-1,-1,-1, 0,1,1,1]
dy = [0, -1, -1, 0, 1, 1,1,0,-1]

ddx = [-1,-1,1,1]
ddy = [-1, 1, 1,-1]


n, m = map(int, input().split())
g = deque([])
for i in range(n):
    g.append(list(map(int, input().split())))

move = []
for i in range(m):
    d, s = map(int,input().split())
    move.append((d,s))

clouds = [[n-1, 0], [n-1, 1], [n-2,0], [n-2,1]]

for d, s in move:
    new_clouds = []
    for x, y in clouds:

        nx, ny = (x+s*dx[d]) % n, (y+s*dy[d])% n
        g[nx][ny] += 1
        new_clouds.append((nx,ny))

    for a, b in new_clouds:

        cnt = 0
        for i in range(4):
            nx = a+ddx[i]
            ny = b+ddy[i]

            if nx<0 or ny <0 or ny >= n or nx >=n:
                continue

            elif g[nx][ny] > 0:
                cnt += 1
        g[a][b] += cnt

    new = []
    for i in range(n):
        for j in range(n):
            if (i, j) in new_clouds or g[i][j] < 2:
                continue
            else:
                new.append((i,j))
                g[i][j] -= 2

    clouds = new
s = 0
for row in g:
    s += sum(row)
print(s)