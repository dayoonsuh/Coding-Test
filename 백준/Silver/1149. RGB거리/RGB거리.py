import sys

def solve(a,b):
    if a == n-1:
        return price[a][b]

    if (a,b) in visited:
        return visited[(a,b)]
    else:

        if b == 0:
            visited[(a, b)] = price[a][b] + min(solve(a+1, 1), solve(a+1, 2))
            return visited[(a,b)]
        elif b ==1:
            visited[(a, b)] = price[a][b] + min(solve(a+1, 0), solve(a+1, 2))
            return visited[(a,b)]
        elif b ==2:
            visited[(a, b)] = price[a][b] + min(solve(a+1, 0), solve(a+1, 1))
            return visited[(a,b)]



price = []
visited = {}
answer = []

if __name__ == '__main__':
    n = int(sys.stdin.readline())

    for t in range(n):
        price.append(list(map(int,sys.stdin.readline().split())))

    for i in range(3):
        answer.append(solve(0,i))

    print(min(answer))
