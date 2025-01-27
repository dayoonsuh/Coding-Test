def solution(s):
    first = None
    first_cnt = 0
    other_cnt = 0
    answer = 0
    for i in range(len(s)):
        letter = s[i]
        
        if first is None:
            first = letter
            first_cnt += 1

        elif first == letter:
            first_cnt += 1
        
        else:
            other_cnt += 1
        
        if first_cnt == other_cnt:
            answer += 1
            first = None
            first_cnt, other_cnt = 0, 0
            
    if other_cnt > 0 or first_cnt > 0:
        answer += 1

    return answer