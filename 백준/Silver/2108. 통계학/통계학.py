import sys
import math


if __name__ =='__main__':
    n = int(sys.stdin.readline())
    data = [int(sys.stdin.readline().strip()) for _ in range(n)]

    print(round(sum(data)/len(data)))

    data.sort()
    print(data[len(data)//2])
    #
    mode = dict(zip(data,[0 for _ in range(len(data))]))
    for x in data:
        mode[x] +=1

    cnt = max(mode.values())
    cnt_list=[]
    for x in mode:
        if mode[x] == cnt:
            cnt_list.append(x)
    cnt_list.sort()
    if len(cnt_list)==1:
        print(cnt_list[0])
    else:
        print(cnt_list[1])

    print(max(data)-min(data))