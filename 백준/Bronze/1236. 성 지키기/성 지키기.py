n, m = map(int, input().split())
castle = [list(input()) for _ in range(n)]

row_has_guard = [False] * n
col_has_guard = [False] * m

for i in range(n):
    for j in range(m):
        if castle[i][j] == 'X':
            row_has_guard[i] = True
            col_has_guard[j] = True

print(max(row_has_guard.count(False), col_has_guard.count(False)))

