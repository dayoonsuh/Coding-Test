from itertools import combinations

n = int(input())
l = list(map(int,input().split()))

comb_list = []
for i in range(n):
    for element in combinations(l,i+1):
        comb_list.append(element)

sum_list = set()
for element in comb_list:
        sum_list.add(sum(element))


current = 1
while current in sum_list:
    current += 1

print(current)