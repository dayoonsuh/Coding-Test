import sys
n, m = map(int, input().split())
chess = []
count = []

for _ in range(n):
    chess.append(sys.stdin.readline().strip())

wrong_cases = []
for i in range(n-7):
    for j in range(m-7):
        wrongs1 = 0
        wrongs2 = 0
        for k in range(i, i+8):
            for l in range(j, j+8):
                if (k+l) % 2 == 0:
                    if chess[k][l] != 'W':
                        wrongs1 += 1
                    if chess[k][l] != 'B':
                        wrongs2 += 1
                else:
                    if chess[k][l] != 'B':
                        wrongs1 += 1
                    if chess[k][l] != 'W':
                        wrongs2 += 1
        count.append(min(wrongs1, wrongs2))

print(min(count))