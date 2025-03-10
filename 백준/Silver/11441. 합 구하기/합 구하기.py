import sys


if __name__ == '__main__':
    n = int(sys.stdin.readline())
    numlist = [0]+list(map(int,sys.stdin.readline().split()))


    for i in range(1,n+1):
        numlist[i] = numlist[i-1]+numlist[i]

    m = int(sys.stdin.readline())
    for mm in range(m):
        i, j = map(int,sys.stdin.readline().split())
        print(numlist[j]-numlist[i-1])
