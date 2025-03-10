import sys

n, p = map(int, sys.stdin.readline().split())

m = [[0]*(n+1)] + [[0] for _ in range(n)]

for i in range(1, n+1):
    m[i] += list(map(int, sys.stdin.readline().split()))

psum = [[0 for _ in range(n+1)] for _ in range(n+1) ]

for i in range(1, n+1):
    for j in range(1, n+1):
        psum[i][j] = psum[i-1][j]+psum[i][j-1]+m[i][j] - psum[i-1][j-1]

for i in range(p):
    x1, y1, x2, y2 = map(int, sys.stdin.readline().split())
    print(psum[x2][y2]-psum[x1-1][y2]-psum[x2][y1-1]+psum[x1-1][y1-1])