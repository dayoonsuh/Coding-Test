import sys

if __name__ == '__main__':
    n = int(sys.stdin.readline().strip())

    nums = sorted(map(int, sys.stdin.readline().split()))

    m = int(sys.stdin.readline().strip())

    mums = list(map(int, sys.stdin.readline().split()))

    for mum in mums:
        exist = False
        st = 0
        end = len(nums)-1

        while st <= end:
            mid = (st + end) // 2
            if mum == nums[mid]:
                exist = True
                break
            elif mum > nums[mid]:
                st = mid+1
            elif mum < nums[mid]:
                end = mid-1

        if exist:
            print(1)
        else:
            print(0)