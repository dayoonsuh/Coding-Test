import sys
n = int(sys.stdin.readline())
num_list = list(map(int, sys.stdin.readline().split()))

sorted_nums = sorted(list(set(num_list)))
dic = {}
i = 0
for num in sorted_nums:
    dic[num] = i
    i += 1

for num in num_list:
    print(dic[num], end=" ")