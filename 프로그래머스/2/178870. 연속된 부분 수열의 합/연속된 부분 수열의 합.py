def solution(sequence, k):
    start, end = 0, 0
    current_sum = sequence[0]
    answer = []
    min_length = float('inf')

    while end < len(sequence):
        if current_sum == k:
            if (end - start) < min_length:
                min_length = end - start
                answer = [start, end]

        if current_sum < k:
            end += 1
            if end < len(sequence):
                current_sum += sequence[end]
        else:
            current_sum -= sequence[start]
            start += 1

    return answer