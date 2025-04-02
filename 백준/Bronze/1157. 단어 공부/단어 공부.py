from collections import Counter

word = input().lower()
if len(word) == 1:
    print(word.upper())
    quit()

max_cnt = 0
max_char = {}
counter = Counter(word)
for char, cnt in counter.items():
    if cnt > max_cnt:
        max_cnt = cnt
        max_char = {char}
    elif cnt == max_cnt:
        max_char.add(char)

if len(max_char)>1:
    print("?")
else:
    print(next(iter(max_char)).upper())
