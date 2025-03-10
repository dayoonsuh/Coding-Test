import sys

n, m = map(int, sys.stdin.readline().split())

people = {}

for i in range(n + m):
    name = sys.stdin.readline().strip()
    if name not in people:
        people[name] = 1
    else:
        people[name] += 1

dbj = []
for name, count in people.items():
    if count > 1:
        dbj.append(name)

print(len(dbj))
for name in sorted(dbj):
    print(name)