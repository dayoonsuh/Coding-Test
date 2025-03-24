
from collections import deque

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs_fire(fire_queue, fire_time, R, C):

    while fire_queue:
        x, y = fire_queue.popleft()
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0<= nx < R and 0 <= ny < C and fire_time[nx][ny] == -1 and maze[nx][ny] != '#':
                fire_queue.append((nx, ny))
                fire_time[nx][ny] = fire_time[x][y] + 1

def bfs_jihoon(jihoon_start, fire_time, R, C):
    jihoon_queue = deque([jihoon_start])
    jihoon_time = [[-1] * C for _ in range(R)]
    jihoon_time[jihoon_start[0]][jihoon_start[1]] = 0

    while jihoon_queue:
        x, y = jihoon_queue.popleft()

        if x == R-1 or x == 0 or y == 0 or y == C-1:
            # print(jihoon_time)
            return jihoon_time[x][y] + 1
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < R and 0 <= ny < C and maze[nx][ny] != '#' and jihoon_time[nx][ny] == -1:
                
                if jihoon_time[x][y] + 1 < fire_time[nx][ny] or fire_time[nx][ny] == -1:
                    jihoon_queue.append((nx, ny))
                    jihoon_time[nx][ny] = jihoon_time[x][y] + 1

    return -1


R, C = map(int, input().split())
maze = [list(input().strip()) for _ in range(R)]


fire_time = [[-1] * C for _ in range(R)]
fire_queue = deque()
jihoon_start = None
for r in range(R):
    for c in range(C):
        if maze[r][c] == 'J':
            jihoon_start = (r, c)
        elif maze[r][c] == 'F':
            fire_time[r][c] = 0
            fire_queue.append((r, c))

bfs_fire(fire_queue, fire_time, R, C)
# print(fire_time)

result = bfs_jihoon(jihoon_start, fire_time, R, C)

if result == -1:
    print("IMPOSSIBLE")
else:
    print(result)


