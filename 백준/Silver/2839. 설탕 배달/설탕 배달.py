import sys

def sugar(n):
    bag = 0

    while n >=0:
        if n%5 == 0:
            return bag + (n//5)
        else:
            n -=3
            bag +=1
    return -1


if __name__ =='__main__':
    n = int(sys.stdin.readline())

    print(sugar(n))

