import sys

P = [0, 1, 1, 1, 2, 2, 3, 4, 5, 7, 9]
if __name__ == '__main__':

    for i in range(11,101):
        P.append(P[i - 1] + P[i - 5])

    t = int(sys.stdin.readline())

    for tc in range(t):

        n = int(sys.stdin.readline())

        print(P[n])

