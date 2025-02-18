def solution(queue1, queue2):
    from collections import deque
    same = (sum(queue1) + sum(queue2))/2

    queue1 = deque(queue1)
    queue2 = deque(queue2)
    max_cnt = 3 * len(queue1) - 3
    cnt = 0

    sum1 = sum(queue1)
    sum2 = sum(queue2)
    while sum1 != same:
        if sum2 < same:
            sum1 -= queue1[0]
            sum2 += queue1[0]
            queue2.append(queue1.popleft())
            
            
        elif sum1 < same:
            sum2 -= queue2[0]
            sum1 += queue2[0]
            queue1.append(queue2.popleft())
            
        
        cnt += 1

        if cnt > max_cnt:
            return -1

    return cnt