n = int(input())
m = int(input())
pos = list(map(int, input().split()))
st, end = 0, n

if n == 1:
    print(1)
elif m == 1:
    print(max(pos[0]-st, end-pos[0]))
else:
    ans = max(pos[0]-st, end-pos[-1])
    for i in range(len(pos)-1):
        while pos[i+1]-pos[i] > 2*ans:
            ans += 1
    
    print(ans)