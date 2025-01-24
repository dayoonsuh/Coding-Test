from collections import Counter

def solution(array):
    if len(array) == 1:
        return array[0]
    
    array = sorted(array)

    start = 0
    cur_idx = start + 1

    most_common = array[start]
    max_count = 0
    count = 0

    only = True
    

    while cur_idx <= len(array):
        if cur_idx==len(array) or array[start] != array[cur_idx] :
            count = cur_idx - start
            if count > max_count:
                max_count = count
                most_common = array[start]
                only = True

            elif count == max_count:
                only = False
            
            start = cur_idx

        cur_idx += 1

    if only:
        return most_common
    else:
        return -1 