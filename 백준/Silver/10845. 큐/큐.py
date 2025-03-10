import sys

input = sys.stdin.readline
N = int(input())
stack = []
for i in range(N):

    command = input().rstrip()

    if " " in command:
        c, n = command.split()
        stack.append(int(n))
    elif command == 'pop':
        print(stack.pop(0) if len(stack) > 0 else -1)

    elif command == 'size':
        print(len(stack))
    elif command == 'empty':
        print(1 if len(stack) == 0 else 0)
    elif command == 'front':
        if len(stack) > 0:
            print(stack[0])
        else:
            print(-1)
    elif command == 'back':
        if len(stack) > 0:
            print(stack[-1])
        else:
            print(-1)