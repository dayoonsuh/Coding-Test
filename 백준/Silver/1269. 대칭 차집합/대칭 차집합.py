import sys

if __name__ == '__main__':

    n, m = map(int, sys.stdin.readline().split())
    a = set(sys.stdin.readline().split())
    b = set(sys.stdin.readline().split())

    print(len(a.difference(b))+len(b.difference(a)))