class Solution:
    def countElements(self, nums: list[int]) -> int:
        cnt = 0
        if len(nums) <=2 :
            return cnt
        if len(set(nums)) <= 2:
            return cnt

        nums.sort()
        idx = 0
        while nums[idx] == nums[idx+1]:
            idx += 1
        first = idx

        idx = len(nums) -1
        while nums[idx] == nums[idx-1]:
            idx -= 1
        last = idx

        return last - first - 1
