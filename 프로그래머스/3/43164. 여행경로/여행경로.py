from collections import deque  

def solution(tickets):

    fromto = {}
    for dep, arr in tickets:
        if dep not in fromto:
            fromto[dep] = []
        fromto[dep].append(arr)
    for dep in fromto:
        fromto[dep].sort()

    n = len(tickets)
    path = ["ICN"]

    def dfs(current):
        if len(path) == n+1:
            return True
        
        if current not in fromto:
            return False
        
        for i in range(len(fromto[current])):
            next = fromto[current][i]
            fromto[current].pop(i)
            path.append(next)

            if dfs(next):
                return True
            else:
                path.pop()
                fromto[current].insert(i, next)

        return False

    dfs('ICN')

    return path
   