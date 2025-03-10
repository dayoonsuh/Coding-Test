import sys

if __name__ =='__main__':
    n = int(sys.stdin.readline())

    sticks = []
    for i in range(n):
        sticks.append(int(sys.stdin.readline()))

    cur = sticks[-1]
    cnt = 1

    for h in range(n-2,-1,-1):
        if sticks[h]>cur:
            cnt +=1
            cur = sticks[h]

    print(cnt)
