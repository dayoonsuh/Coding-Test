import sys

if __name__ == '__main__':

    n, m = map(int, sys.stdin.readline().split())
    s = {sys.stdin.readline().strip() for _ in range(n)}
    cnt = 0

    for i in range(m):
        q = sys.stdin.readline().strip()
        if q in s:
            cnt +=1

    print(cnt)