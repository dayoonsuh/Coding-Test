from collections import deque

def oob(pos, r, c):
    x, y = pos[0], pos[1]
    if x < 0 or y < 0 or x >=r or y >= c:
        return False
    
    return True

def solution(maps):
    directions = [[0,1], [0, -1], [-1, 0], [1,0]]

    row = len(maps)
    col = len(maps[0])
    q = deque()
    visited = set()

    answer = []
    for r in range(row):
        for c in range(col):
            if maps[r][c] == "X":
                continue
            
            if (r, c) not in visited:
                days = 0
                
                q.append((r, c))
                visited.add((r, c))

                while q:
                    x, y = q.popleft()
                    days += int(maps[x][y])

                    for d in directions:
                        nx, ny = x + d[0], y + d[1]
                        if (nx, ny) not in visited and oob((nx, ny), row, col) and maps[nx][ny] != "X":
                            q.append((nx, ny))
                            visited.add((nx, ny))
            
                answer.append(days)

    if len(answer) == 0:
        return [-1]

    return sorted(answer)