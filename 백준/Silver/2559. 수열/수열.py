import sys

n, k = map(int, sys.stdin.readline().split())
temp = list(map(int, sys.stdin.readline().split()))

s = sum(temp[:k])
new_temp = [s]+[0] * (n-k)

for i in range(len(temp)-k):
    s = s - temp[i] + temp[i+k]
    new_temp[i+1] = s

print(max(new_temp))