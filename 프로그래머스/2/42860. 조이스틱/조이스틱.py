def calc(letter):
    return min(ord(letter) - ord('A'), ord('Z')-ord(letter)+1)

def solution(name):
    name = name.upper()
    l = len(name)
    updown = 0

    min_move = l - 1

    for i in range(l):
        updown += calc(name[i])

    for i in range(l):
            next_idx = i+1
            while next_idx < l and name[next_idx] == 'A':
                next_idx += 1

            min_move = min(min_move, i + i + l - next_idx)
            min_move = min(min_move, i + 2 * (l - next_idx) )
    
    return (updown + min_move)