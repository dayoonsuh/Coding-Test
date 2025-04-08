def solution(progresses, speeds):
    answer = []
    cur_idx = 0
    while cur_idx < len(progresses):
        
        days_needed = (100 - progresses[cur_idx])/speeds[cur_idx]
        if days_needed % 1 > 0:
            days_needed += 1
        for i in range(len(progresses)):
            progresses[i] += int(days_needed) * speeds[i]

        cnt = 0
        for j in range(cur_idx, len(progresses)):
            if progresses[j] >= 100:
                cnt += 1
            else:
                break
        # print(progresses)

        answer.append(cnt)

        cur_idx += cnt

    return answer