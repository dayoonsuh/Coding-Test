import sys
h = [int(sys.stdin.readline().strip()) for _ in range(9)]

for i in range(9):
    for j in range(i+1,9):
        if 100 == sum(h) - (h[i] + h[j]):
            num1,num2=h[i],h[j]

h.remove(num1)
h.remove(num2)

for num in sorted(h):
    print(num)