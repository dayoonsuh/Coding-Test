def solution(board, h, w):
    answer = 0
    bx, by = len(board[0]), len(board)
    dir = [[0, 1, -1, 0], [1, 0, 0, -1]]
 
    for i in range(4):
        nh, nw = h+dir[0][i], w+dir[1][i]
        if 0 <= nh < by and 0<=nw<bx:
            print(board[nh][nw], nh, nw)
            if board[nh][nw] == board[h][w]:
                
                answer += 1
        
    return answer
