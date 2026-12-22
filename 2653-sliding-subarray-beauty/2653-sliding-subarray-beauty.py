
class Solution:
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:

        n = len(nums)
        beauty = []
        freq = {}
        left = 0
        for right in range(n):
            freq[nums[right]] = freq.get(nums[right], 0) + 1
            if right - left + 1 > k:
                freq[nums[left]] -= 1
                if freq[nums[left]] == 0:
                    del freq[nums[left]]
                left += 1
            if right - left + 1 == k:
                sorted_freq = sorted(freq.items())
                count = 0
                for num, freq_cnt in sorted_freq:
                    count += freq_cnt
                    if count >= x:
                        if num < 0:
                            beauty.append(num)
                        else:
                            beauty.append(0)
                        break
        return beauty
