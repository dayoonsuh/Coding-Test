def oob(pos, r, c):
    x, y = pos[0], pos[1]
    if x < 0 or y < 0 or x >=r or y >= c:
        return False
    
    return True

def solution(places):
    answer = []

    directions = [[0,1], [0, -1], [-1, 0], [1,0]]

    for place in places:
        isSafe = True
        for r in range(5):
            for c in range(5):
                
                if place[r][c] == "P":
                    
                    q = [(r, c)]
                    visited = {(r, c)}

                    while q:
                        x, y = q.pop(0)

                        for d in directions:
                            nx, ny = x+d[0], y+d[1]
                            if (nx, ny) not in visited and oob((nx, ny), 5, 5) and place[nx][ny] != "X":
                                dist = abs(nx-r)+abs(ny-c)
                                if dist <= 2:
                                    if place[nx][ny] == "P":
                                        isSafe = False
                                        break
                                    q.append((nx, ny))
                                    visited.add((nx, ny))
                          
                        if not isSafe: 
                            break
                    
                if not isSafe: 
                    break
            if not isSafe: 
                        break
        if isSafe:
            answer.append(1)
        else:
            answer.append(0)
                

    return answer
