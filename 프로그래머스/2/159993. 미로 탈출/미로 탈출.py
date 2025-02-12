from collections import deque

def oob(pos, r, c):
    x, y = pos[0], pos[1]
    if x < 0 or y < 0 or x >=r or y >= c:
        return False
    
    return True

def solution(maps):
    for r in range(len(maps)):
        for c in range(len(maps[0])):
            if maps[r][c] == "S":
                start = (r, c)
    
    visit_lever = False

    q = deque([(start, 0)])
    visited = {start}

    directions = [[0,1], [0, -1], [-1, 0], [1,0]]
    r, c = len(maps), len(maps[0])

    while q and not visit_lever:
        pos, time = q.popleft()
        x, y = pos[0], pos[1]
        
        for d in directions:
            nx, ny = x+d[0], y+d[1]
            if (nx, ny) not in visited and oob((nx, ny), r, c) and maps[nx][ny] != "X":
                q.append(((nx, ny), time + 1))
                visited.add((nx, ny))
                if maps[nx][ny] == "L":
                    visit_lever = True
                    break
        if visit_lever:
            break
    
    if not visit_lever:
        return -1

    q = deque([((nx, ny), time+1)])
    visited = {(nx, ny)}

    visit_exit = False
    while q:
        pos, time = q.popleft()
        x, y = pos[0], pos[1]
        
        for d in directions:
            nx, ny = x+d[0], y+d[1]
            if (nx, ny) not in visited and oob((nx, ny), r, c) and maps[nx][ny] != "X":
                q.append(((nx, ny), time + 1))
                visited.add((nx, ny))
                if maps[nx][ny] == "E":
                    visit_exit = True
                    return time+1
    if not visit_exit:
        return -1