import sys



def chk():
    x1, y1 = v[0] % n, v[0] // n
    x2, y2 = v[1] % n, v[1] // n
    x3, y3 = v[2] % n, v[2] // n
    return (y1-y2)*(x1-x3) == (x1-x2)*(y1-y3)


def solve(idx, cnt):
    if cnt == 3:
        if chk():
            global answer
            answer += 1
        return


    for i in range(idx, 26):
        if pos[i] == -1:
            continue
        v.append(pos[i])
        solve(i+1,cnt+1)
        v.pop()


def ctoi(ch):
    return ord(ch) - 65


global answer
answer = 0

if __name__ == '__main__':
    n = int(sys.stdin.readline())
    puzzle = []

    v = []


    pos = [-1 for _ in range(26)]

    for i in range(n):
        puzzle.append(list(sys.stdin.readline().strip()))

    for i in range(n):
        for j in range(n):
            if puzzle[i][j] == '.':
                continue
            else:
                pos[ctoi(puzzle[i][j])] = n*i+j

    solve(0,0)
    print(answer)