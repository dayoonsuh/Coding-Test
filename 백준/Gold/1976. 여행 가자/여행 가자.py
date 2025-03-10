import sys


def find(u):
    if par[u] <0 :
        return u

    par[u] = find(par[u])
    return par[u]


def merge(u,v):
    u = find(u)
    v = find(v)

    if u ==v:
        return

    par[u] = v



if __name__ =='__main__':

    n = int(sys.stdin.readline())
    m = int(sys.stdin.readline())

    data = []

    par = [-1 for _ in range(n+1)]


    for mm in range(n):
        data.append(list(map(int,sys.stdin.readline().split())))


    plan = [0]+list(map(int,sys.stdin.readline().split()))


    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == 1:
                merge(i+1,j+1)


    ans = True


    for j in range(1,len(plan)-1):
        if find(plan[j]) != find(plan[j+1]):
            ans = False
            break

    if ans:
        print('YES')
    else:
        print('NO')
