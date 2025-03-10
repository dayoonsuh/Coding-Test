n = int(input())
wine = [0]
for i in range(n):
    wine.append(int(input()))
dp = [0] * (n+1)
if n == 1:
    print(wine[1])
elif n == 2:
    print(wine[1]+wine[2])
else:
    dp[1] = wine[1]
    dp[2] = wine[1]+wine[2]
    for w in range(3,n+1):
        dp[w] = max(wine[w] + max(dp[w-2], dp[w-3]+wine[w-1]), dp[w-1])
    
    # print(dp)

    print(max(dp))