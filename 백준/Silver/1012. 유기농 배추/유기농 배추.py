import sys
sys.setrecursionlimit(10**4)

g = set()
done = set()
dy = [-1, 1, 0, 0]
dx = [0, 0, -1, 1]

def oob(y,x):
    return y<0 or x<0 or y>=n or x>=m

def dfs(y,x):
    p = (y, x);
    done.add(p)

    for dir in range(4):
        ny = y+dy[dir]
        nx = x+dx[dir]

        if oob(ny,nx) or (ny, nx) in done or (ny, nx) not in g:
            continue
        dfs(ny,nx)




if __name__ == '__main__':

    tc = int(input())

    for z in range(tc):
        m,n,k = map(int, input().split())
        cnt = 0
        for i in range(k):
            x,y = map(int,input().split())
            g.add((y,x))

        for pos in g:
            if pos not in done:

                dfs(pos[0],pos[1])
                cnt += 1

        print(cnt)
        g.clear()
        done.clear()




