import sys


def f(num):
    move = 0
    for i in range(1,n):
        newpos = i*num
        move += abs(light[i]-newpos)
    return move

if __name__ == '__main__':
    n = int(sys.stdin.readline())
    light = list(map(int,sys.stdin.readline().split()))

    l, r = 0, 10**9

    while r-l >2:

        m1 = l + (r-l)//3
        m2 = l + 2*(r-l)//3

        if f(m1)<f(m2):
            r = m2
        else:
            l = m1



    mov = f(r)
    ans = r
    for j in range(l, r):
        if f(j) < mov:
            mov = f(j)
            ans = j

    print(mov)