import sys

input = sys.stdin.readline
N = int(input())
deque = []
for i in range(N):

    command = input().rstrip()

    if " " in command:
        c, n = command.split()
        if c == 'push_front':
            deque.insert(0, n)
        else:
            deque.append(n)

    elif command == 'pop_front':
        print(deque.pop(0) if len(deque) > 0 else -1)
    elif command == 'pop_back':
        print(deque.pop() if len(deque) > 0 else -1)
    elif command == 'size':
        print(len(deque))
    elif command == 'empty':
        print(1 if len(deque) == 0 else 0)
    elif command == 'front':
        print(deque[0] if len(deque) > 0 else -1)
    elif command == 'back':
        print(deque[-1] if len(deque) > 0 else -1)