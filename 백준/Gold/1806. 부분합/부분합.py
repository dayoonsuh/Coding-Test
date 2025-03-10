import sys

if __name__ == '__main__':
    n, s = map(int, sys.stdin.readline().split())
    numlist = list(map(int, sys.stdin.readline().split()))

    leng = 10**9

    p1, p2 = 0, 0

    sunn = numlist[0]

    while p2 < n:
        if sunn < s:
            if p2 == n-1:
                break
            p2 +=1
            sunn += numlist[p2]
        else:
            leng = min(leng,p2-p1+1)
            sunn -= numlist[p1]
            p1 +=1

    if leng == 10**9:
        print(0)
    else:
        print(leng)

