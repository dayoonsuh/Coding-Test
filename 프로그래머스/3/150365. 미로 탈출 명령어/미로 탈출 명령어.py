
import sys
from collections import deque

def check_boundary(r, c, n, m):
    if r < 0 or r >= n or c < 0 or c >= m:
        return False
    else:
        return True

def solution(n, m, x, y, r, c, k):

    if abs(x-r) + abs(y-c) > k:
        return 'impossible'
    
    r, c = r-1, c-1

    # dir = [[1,0,0,-1], [0, -1, 1,0]]
    # letter = ['d', 'l', 'r', 'u']
    dir = [[-1,0,0,1], [0, 1, -1,0]]
    letter = ['u', 'r', 'l', 'd']
    answers = []

    q = deque()
    q.append(((x-1,y-1), ""))

    while q:
        (cx, cy), word = q.pop()
        word_length = len(word)
        remaining_dist = k-word_length
        manhattan = abs(cx-r) + abs(cy-c)

        if word_length == k and cx == r and cy == c:
            # answers.append(word)
            return word
        
        if (remaining_dist-manhattan) % 2 == 1 or manhattan > remaining_dist:
            continue

        elif word_length+1 <= k:
        
            for i in range(4):
                nx, ny = cx + dir[0][i], cy + dir[1][i]
                nword = word+letter[i]

                distance = abs(nx-r) + abs(ny-c)

                if check_boundary(nx, ny, n, m) and distance <= k :
                    q.append(((nx, ny), nword))
                
    
    if len(answers) == 0:
        return 'impossible'