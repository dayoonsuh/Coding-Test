import sys

def solve(a, b, c, d):

    sq = pSum[c][d] - pSum[a-1][d] - pSum[c][b-1]+pSum[a-1][b-1]

    return sq

n, m = map(int,sys.stdin.readline().split())

l = [[0 for _ in range(m+1)]]
for i in range(n):
    l.append([0]+list(map(int,sys.stdin.readline().split())))


pSum = [[0 for _ in range(m+1)] for _ in range(n+1)]

for i in range(1,n+1):
    for j in range(1,m+1):
        pSum[i][j] = pSum[i-1][j]+pSum[i][j-1]-pSum[i-1][j-1]+l[i][j]


k = int(sys.stdin.readline())

for t in range(k):
    i, j, x, y = map(int,sys.stdin.readline().split())

    print(solve(i, j, x, y))