import sys


if __name__ == '__main__':
    x,y = map(int, sys.stdin.readline().split())
    z = (100*y)//x
    ans = -1

    l, r = 1, 10**9


    if z == 99 or z == 100:
        print(ans)
    else:
        while l <= r:
            mid = (l+r)//2
            nx, ny = x+mid, y+mid

            if 100*(ny)//(nx) > z:
                r = mid -1
                ans = mid

            else:
                l= mid+1


        print(ans)
