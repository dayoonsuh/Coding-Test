import sys

def solution(M, N):
    
    m, n = min(M,N), max(M, N)
    
    answer = (m-1) + m*(n-1)
    return answer