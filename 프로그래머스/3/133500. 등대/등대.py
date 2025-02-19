import sys
sys.setrecursionlimit(100000)

def solution(n, lighthouse):
    edges = {}

    for a, b in lighthouse: #인접 리스트 생성성
        if a in edges:
            edges[a].append(b)
        else:
            edges[a] = [b]
        if b in edges:
            edges[b].append(a)
        else:
            edges[b] = [a]
    # print(edges)
    dp = [[0,0] for _ in range(n+1)]

    visited = [False] * (n + 1)


    def dfs(node):

        visited[node] = True
        dp[node][1] = 1  # 현재 노드를 켜는 경우 (기본값 1)

        for child in edges[node]:
            if not visited[child]:
                dfs(child)
                dp[node][0] += dp[child][1] # 현재 노드가 꺼져있으면 자식은 다 켜져있어야함함
                dp[node][1] += min(dp[child][0], dp[child][1]) #현재 노드가 켜져있으면 자식은 꺼져도 되고 켜져도 됨

    dfs(1)
    answer = min(dp[1][0], dp[1][1])
    return answer