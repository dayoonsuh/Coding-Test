def bfs(cur):
    qu =[]
    qu.append(cur)
    done.add(cur)


    while qu:
        value = qu.pop(0)
        print(value,end=' ')
        for x in g[value]:
            if x not in done:
                done.add(x)
                qu.append(x)

def dfs(cur):
    done.add(cur)
    print(cur,end=' ')

    for x in g[cur]:

        if x not in done:
            done.add(x)
            cur = x
            dfs(cur)

done = set()
g ={}
v, e, st = map(int, input().split())
for i in range(v):
    g[i+1]=[]
for i in range(e):
    a,b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

for i in range(v):
    g[i+1].sort()


dfs(st)
print()
done.clear()
bfs(st)

