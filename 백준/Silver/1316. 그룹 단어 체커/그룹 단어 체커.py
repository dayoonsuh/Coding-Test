import sys

n = int(sys.stdin.readline().strip())
count = 0

for i in range(n):
    isgroup = True

    word = sys.stdin.readline().strip()
    wordset = set()

    for c in range(len(word)):
        if word[c] in wordset:
            if word[c-1] != word[c]:
                isgroup = False
                break
        else:
            wordset.add(word[c])

    if isgroup:
        count += 1

print(count)