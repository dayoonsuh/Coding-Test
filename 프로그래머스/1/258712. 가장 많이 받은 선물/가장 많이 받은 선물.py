def solution(friends, gifts):
    friends_dict = {}
    received = {}
    gave = {}
    gift_rate = {}
    will_receive = {}
    for name in friends:
        friends_dict[name] = {}
        received[name] = 0
        gave[name] = 0
        gift_rate[name] = 0
        will_receive[name] = 0

    for item in gifts:
        f1, f2 = item.split(" ")
        print(f1, f2)
        if f2 not in friends_dict[f1]:
            friends_dict[f1][f2] = 1
        else:
            friends_dict[f1][f2] += 1
        
        gave[f1] += 1
        received[f2] += 1

    for name in friends:
        gift_rate[name] = gave[name] - received[name]
    
    for i in range(len(friends)):
        for j in range(len(friends)):
            if i==j:
                continue

            f1, f2 = friends[i], friends[j]
            if f2 in friends_dict[f1] and f1 in friends_dict[f2]:# gave gift to each other
                print(f"{f1} and {f2} gave gifts to each other")
                if friends_dict[f1][f2] > friends_dict[f2][f1]: # f1 gave more gifts
                    will_receive[f1] += 1
                elif friends_dict[f1][f2] < friends_dict[f2][f1]: # f2 gave more gifts
                    will_receive[f2] += 1
                else:
                    if gift_rate[f1] > gift_rate[f2]:
                        will_receive[f1] += 1
                    elif gift_rate[f1] < gift_rate[f2]:
                        will_receive[f2] += 1
            
            elif f2 not in friends_dict[f1] and f1 not in friends_dict[f2]:
                print(f"{f1} and {f2} did not gave gifts to each other")
                if gift_rate[f1] > gift_rate[f2]:
                    will_receive[f1] += 1
                elif gift_rate[f1] < gift_rate[f2]:
                    will_receive[f2] += 1
                
            elif f2 in friends_dict[f1] and f1 not in friends_dict[f2]:
                will_receive[f1] += 1
            elif f2 not in friends_dict[f1] and f1 in friends_dict[f2]:
                will_receive[f2] += 1

    return int(max(will_receive.values())/2)