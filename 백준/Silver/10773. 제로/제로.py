import sys

n = int(sys.stdin.readline())
q = []
for _ in range(n):
    num = int(sys.stdin.readline())
    if num == 0:
        q.pop()
    else:
        q.append(num)
print(sum(q))