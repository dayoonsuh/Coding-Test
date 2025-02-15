def check_bingo(board, s):

    if s in board or any("".join(col) == s for col in zip(*board)):
        return True
    elif board[0][0]+board[1][1]+board[2][2] == s or board[2][0]+board[1][1]+board[0][2] == s:
        return True

    return False

def solution(board):
    x = []
    o = []
    x_count = 0
    o_count = 0

    for i in range(3):
        for j in range(3):
            if board[i][j] == "X":
                x_count += 1
            elif board[i][j] == "O":
                o_count += 1
    
    if x_count == 0 and o_count == 0:
        return 1
    
    if o_count - x_count > 1:
        return 0
    
    if o_count >= x_count:
        if o_count < 3 or (o_count == 3 and x_count==2):
            return 1
        elif o_count >= 3:
            isObingo = check_bingo(board,"OOO")
            isXbingo = check_bingo(board,"XXX")
            # print(isObingo)
            # print(isXbingo)

            if isObingo and isXbingo: # both cannot win
                return 0
            elif not isObingo and not isXbingo: # both didn't win
                return 1
            elif isObingo and not isXbingo: 
                if o_count > x_count:
                    return 1
                else:
                    return 0
            elif isXbingo and not isObingo:
                if o_count > x_count:
                    return 0
                else:
                    return 1

    else:
        return 0