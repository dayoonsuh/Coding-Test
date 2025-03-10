import sys


if __name__ == '__main__':

    n = int(sys.stdin.readline())
    series = list(map(int,sys.stdin.readline().split()))
    dp = [1 for _ in range(n)]

    count = 1

    if len(series) ==1:
        print(1)

    else:
        for i in range(n):
            for j in range(i):
                if series[j]<series[i]:
                    dp[i] = max(dp[i],dp[j]+1)


        print(max(dp))