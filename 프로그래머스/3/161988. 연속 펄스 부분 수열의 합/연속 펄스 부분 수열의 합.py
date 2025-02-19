def solution(sequence):
    # multiply [-1, 1, -1, ...]
    for i in range(0,len(sequence), 2):
        sequence[i] *= -1

    cache = [None] * len(sequence)
    cache[0] = sequence[0]

    for i in range(1, len(sequence)):
        cache[i] = max(0, cache[i-1]) + sequence[i]

    a1 = max(cache)

    for i in range(len(sequence)):
        sequence[i] *= -1
    
    cache = [None] * len(sequence)
    cache[0] = sequence[0]

    for i in range(1, len(sequence)):
        cache[i] = max(0, cache[i-1]) + sequence[i]

    a2 = max(cache)

    answer = max(a1, a2)
    return answer