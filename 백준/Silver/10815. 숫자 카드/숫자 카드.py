import sys

def solve(c):
    start = 0
    end = n-1
    while start <= end:
        mid = (start + end) // 2
        if c == s_card[mid]:
            return 1
        elif c < s_card[mid]:
            end = mid-1
        else:
            start = mid+1


    return 0

if __name__ == '__main__':
    n =int(sys.stdin.readline())
    s_card = sorted(list(map(int,sys.stdin.readline().split())))

    m = int(sys.stdin.readline())
    f_card = list(map(int,sys.stdin.readline().split()))

    for i in range(m):

        cur  = f_card[i]
        print(solve(cur),end=' ')
