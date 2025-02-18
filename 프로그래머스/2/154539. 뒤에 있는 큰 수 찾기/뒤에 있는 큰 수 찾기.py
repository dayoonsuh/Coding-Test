def solution(numbers):
    answer = []
    stack = []
    
    for num in reversed(numbers):
        while stack:
            if stack[-1]> num:
                answer.append(stack[-1])
                stack.append(num)
                break
            else:
                stack.pop()
        if len(stack) == 0:
            stack.append(num)
            answer.append(-1)


    return answer[::-1]