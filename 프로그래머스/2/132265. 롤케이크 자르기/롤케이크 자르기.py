def solution(topping):
    types = set(topping)

    old, young = set(topping), set()
    old_cnt, young_cnt = len(types), 0
    
    freq = {}
    for top in topping:
        if top not in freq:
            freq[top] = 1
        else:
            freq[top] += 1

    ways = 0
    
    while old_cnt>0:
        top = topping.pop()
        freq[top] -= 1

        if top not in young: # 동생이 처음 먹는 토핑 종류일 때
            young.add(top)
            young_cnt += 1
                   
        if freq[top] == 0:
            old_cnt -= 1
        
        if old_cnt == young_cnt:
            ways += 1
        
    return ways