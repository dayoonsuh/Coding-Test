n = int(input())

cls = [list(map(int, input().split()) )for _ in range(n)]
same = {s:set() for s in range(n)}

for year in range(5):
    for i in range(n-1):
        for j in range(i+1, n):
            if cls[i][year] == cls[j][year]:
                same[i].add(j)
                same[j].add(i)

max_cnt = 0
max_std = 0
for std, sames in same.items():
    cnt = len(sames)
    if cnt > max_cnt:
        max_cnt = cnt
        max_std = std

print(max_std + 1)