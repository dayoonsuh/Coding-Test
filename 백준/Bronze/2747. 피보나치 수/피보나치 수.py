n = int(input())
first = 0
second = 1
answer = first + second
for i in range(n-2):
    
    first = second
    second = answer
    answer = first+second
    
print(answer)