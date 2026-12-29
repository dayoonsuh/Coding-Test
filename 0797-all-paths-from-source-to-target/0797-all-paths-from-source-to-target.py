from collections import deque

class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        
        start = 0
        paths = []

        def dfs(history, idx):
            if idx == len(graph) - 1:
                paths.append(history.copy())
            else:
                for e in graph[idx]:
                    if e not in history:
                        history.append(e)
                        dfs(history, e)
                        history.pop()

        for e in graph[start]:
            dfs([start, e], e)

        return paths

        return paths