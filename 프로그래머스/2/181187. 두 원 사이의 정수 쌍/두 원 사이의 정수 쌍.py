import math
def solution(r1, r2):
    answer = 0
    for i in range(1, r2 + 1):
        y2 = math.sqrt(r2**2 - i**2)
        y1 = math.sqrt(r1**2 - i**2) if r1**2 - i**2 >= 0 else 0
        answer += (math.floor(y2) - math.ceil(y1) + 1)
    
    return answer * 4