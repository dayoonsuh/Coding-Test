def solution(diffs, times, limit):
    start = 1
    end = max(diffs)

    total_time = 0

    while start<end:
        level = (start + end)//2

        for i in range(len(diffs)):
            diff = diffs[i]
            time = times[i]
            if diff <= level:
                total_time += time
            else:
                total_time += (diff - level) * sum(times[i-1:i+1]) + time

        if total_time <= limit:
            end = level
        elif total_time > limit:
            start = level + 1

        total_time = 0

    return end