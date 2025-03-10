import sys

word = sys.stdin.readline().strip()
word_list = [word]

for i in range(1,len(word)):
    for j in range(len(word)-i+1):
        word_list.append(word[j:j+i])

print(len(set(word_list)))