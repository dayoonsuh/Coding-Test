def solution(n, roads, sources, destination):
    # 돌아올 수 없는 경우: 도로가 아예 없음. or 모든 지역을 거쳤지만 도달하지 못함함
    from collections import deque

    edges ={p:[] for p in range(1,n+1)}
    for a, b in roads:
        edges[a].append(b)
        edges[b].append(a) 

    answer = []
 
    q = deque()
    q.append((destination, 0))


    visited = [0 for _ in range(n+1)]
    visited[destination] = 1

    distances = [0 for _ in range(n+1)]

    while q:
        loc, cnt = q.popleft()
        
        for next_loc in edges[loc]:
            if visited[next_loc] == 0:
                q.append((next_loc, cnt+1))
                visited[next_loc] = 1
                distances[next_loc] = cnt + 1

    for source in sources:
        if source != destination and distances[source] == 0:
            answer.append(-1)
        else:
            answer.append(distances[source])

    return answer