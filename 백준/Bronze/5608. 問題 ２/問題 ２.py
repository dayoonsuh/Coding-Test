t = int(input())
d = {}
for i in range(t):
    a, b = map(str, input().split())
    d[a] = b

st = []

n = int(input())
for i in range(n):
    c = input()
    if c in d:
        st.append(d[c])
    else:
        st.append(c)

print(''.join(st))

