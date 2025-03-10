from collections import deque

k = int(input())
for _ in range(k):
    is_bipartite = True

    v, e = map(int, input().split())
    g = {i: [] for i in range(1, v+1)}
    colors = [0 for _ in range(v+1)]
    colors[1] = 1

    for _ in range(e):
        a, b = map(int, input().split())
        g[a].append(b)
        g[b].append(a)

    visited = set()
    for item in g:
        if item not in visited:

            queue = deque([(item, 1)])
            visited.add(item)

            while queue:
                cur, col = queue.popleft()
                for node in g[cur]:
                    if node in visited:
                        if colors[node] == col:#color assgined and same color with previous node
                            is_bipartite = False
                            break
                    else:
                        if col == 1:
                            new_col = 9
                            colors[node] = new_col
                        else:
                            new_col = 1
                            colors[node] = new_col

                        queue.append((node, new_col))
                        visited.add(node)

    if is_bipartite:
        print("YES")
    else:
        print("NO")
