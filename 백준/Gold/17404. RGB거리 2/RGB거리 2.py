
n = int(input())
prices = []
for i in range(n):
    prices.append(list(map(int, input().split())))


ans=I=1e9
for c in range(3):
    costs = [[0,0,0] for _ in range(n)]
    costs[0] = [I, I, I]
    costs[0][c] = prices[0][c]
    for r in range(1, n):
        costs[r][0] += prices[r][0] + min(costs[r-1][1], costs[r-1][2])
        costs[r][1] += prices[r][1] +min(costs[r-1][0], costs[r-1][2])
        costs[r][2] += prices[r][2] + min(costs[r-1][0], costs[r-1][1])
    costs[-1][c] = 1000001
    ans = min(ans, min(costs[-1]))

print(ans)