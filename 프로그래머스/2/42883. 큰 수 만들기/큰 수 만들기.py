def solution(number, k):
    answer = ''
    l = len(number)
    st = [int(number[0])]
    for i in range(1, l):
        while st and st[-1] < int(number[i]) and k>0:
            st.pop()
            k -=1
        st.append(int(number[i]))

    for n in st:
        answer += str(n)

    if k != 0:
        answer = answer[:-k]

    return answer