import sys

words = set()

if __name__ =='__main__':
    n = int(sys.stdin.readline())

    for a in range(n):
        words.add(sys.stdin.readline().strip())

    words_sort = list(words)
    words_sort.sort()
    words_sort.sort(key=len)

    for word in words_sort:
        print(word)