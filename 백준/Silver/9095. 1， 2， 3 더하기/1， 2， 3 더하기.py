n = int(input())
nums = []
sums = [0 for _ in range(12)]
for i in range(n):
    nums.append(int(input()))

sums[1:4] = [1,2,4]
for i in range(4, len(sums)):
    sums[i] = sums[i-3] + sums[i-2]+sums[i-1]

for j in nums:
    print(sums[j])