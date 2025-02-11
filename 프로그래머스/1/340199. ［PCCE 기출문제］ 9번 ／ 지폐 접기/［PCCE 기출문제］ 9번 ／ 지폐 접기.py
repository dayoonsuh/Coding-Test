def solution(wallet, bill):
    answer = 0
    ww, wh = wallet
    bw, bh = bill
    while not( (bw <= ww and bh <=wh) or (bw <= wh and bh <=ww)):
        if bw > bh:
            bw = bw // 2
        else:
            bh = bh// 2
        answer += 1

    return answer