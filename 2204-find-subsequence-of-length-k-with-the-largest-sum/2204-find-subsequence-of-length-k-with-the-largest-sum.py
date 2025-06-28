class Solution:
    def maxSubsequence(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == k:
            return nums
            
        sorted_nums = sorted(enumerate(nums), key=lambda x: x[1], reverse=True)
        ans = sorted_nums[:k]
        ans = [x[1] for x in  sorted(ans, key=lambda x: x[0])]
        return ans