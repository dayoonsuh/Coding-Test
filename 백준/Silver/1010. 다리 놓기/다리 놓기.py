import sys
import math

if __name__ == '__main__':

    t = int(sys.stdin.readline())
    for i in range(t):
        n, m = map(int,sys.stdin.readline().split())


        ans = math.factorial(m)//(math.factorial(m-n)*math.factorial(n))

        print(ans)