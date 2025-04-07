def solution(n, computers):
    visited = set()
    st =[]
    cnt = 0

    for i in range(n):
        if i not in visited:    
            cnt += 1
            st.append(i)
            visited.add(i)
            while st:
                current = st.pop()
                for j in range(n):
                    if computers[current][j] == 1:
                        if j not in visited:
                            visited.add(j)
                            st.append(j)

    return cnt