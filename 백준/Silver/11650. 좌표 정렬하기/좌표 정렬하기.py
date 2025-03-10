import sys

n = int(sys.stdin.readline().strip())

box = []
for i in range(n):
    x, y = map(int, sys.stdin.readline().split())
    box.append((x, y))

box = sorted(box)
for element in box:
    print(element[0], element[1])