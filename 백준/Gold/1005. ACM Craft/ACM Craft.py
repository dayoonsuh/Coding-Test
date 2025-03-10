import copy
answer = []

if __name__ =='__main__':

    tc = int(input())

    for testcase in range(tc):

        g = {}
        indegree = {}
        qu = []

        n, k = map(int,input().split())
        d = list(map(int,input().split()))


        for a in range(n):
            g[a+1] = []
            indegree[a+1]=0


        for i in range(k):
            start, end = map(int,input().split())
            g[start].append(end)
            indegree[end]+=1

        complete = int(input())

        result = copy.deepcopy(d)


        for j in range(1,n+1):
            if indegree[j] == 0:
                qu.append(j)

        while qu:
            cur = qu.pop(0)
            for x in g[cur]:
                result[x-1] = max(result[cur-1]+d[x-1],result[x-1])

                indegree[x] -=1

                if indegree[x] ==0:
                    qu.append(x)

        answer.append(result[complete-1])
    for ans in range(tc):
        print(answer[ans])
