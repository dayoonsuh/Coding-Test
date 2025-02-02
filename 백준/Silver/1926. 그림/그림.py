import sys
from collections import deque

dir = [[0,0,1,-1], [1, -1, 0,0]]
n, m = map(int, sys.stdin.readline().split())

paper = []

for i in range(n):
    paper.append(list(map(int, sys.stdin.readline().split())))


count = 0
max_size = 0

def check_boundary(r, c):
    if r < 0 or r >= n or c < 0 or c >= m:
        return False
    else:
        return True

q = deque()
visited = set()

for i in range(n):
    for j in range(m):
        if paper[i][j] and (i, j) not in visited:
            count += 1
            size = 0
            q.append((i,j))

            while q:
                cur_x, cur_y = q.popleft()

                if paper[cur_x][cur_y] and (cur_x, cur_y) not in visited:
                    size += 1
                    visited.add((cur_x, cur_y))
                    
                    for d in range(4):
                        new_x, new_y = cur_x+dir[0][d], cur_y+dir[1][d]

                        if check_boundary(new_x, new_y) and paper[new_x][new_y] and (new_x, new_y) not in visited and (new_x, new_y) not in q:
                            q.append((new_x, new_y))
        
                if size > max_size:
                    max_size = size

print(count)
print(max_size)